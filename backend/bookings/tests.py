"""
Tests for the optional check-in / check-out times on manual invoices.

Covers: model fields, API create/update/validation, and PDF output
(both the stored-PDF path in utils.py and the on-the-fly download view).
"""
import datetime
import io
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.files.storage import InMemoryStorage
from django.template.loader import get_template
from pypdf import PdfReader
from rest_framework import status
from rest_framework.test import APITestCase

from bookings.models import Invoice
from settings_app.models import HotelSettings

INVOICES_URL = "/api/v1/bookings/invoices/"


def payload(**overrides):
    data = {
        "invoice_number": "TEST-001",
        "guest_name": "Test Guest",
        "guest_email": "guest@example.com",
        "room_details": "Room 101 (Deluxe)",
        "room_count": 1,
        "check_in": "2026-12-08",
        "check_out": "2026-12-09",
        "nights": 1,
        "base_amount": "1000.00",
        "tax_amount": "180.00",
        "discount_amount": "0.00",
        "total_amount": "1180.00",
    }
    data.update(overrides)
    return data


def make_invoice(**overrides):
    fields = dict(
        invoice_number="TEST-PDF",
        guest_name="Test Guest",
        guest_email="guest@example.com",
        room_details="Room 101 (Deluxe)",
        check_in=datetime.date(2026, 12, 8),
        check_out=datetime.date(2026, 12, 9),
        nights=1,
        base_amount=1000,
        tax_amount=180,
        total_amount=1180,
    )
    fields.update(overrides)
    return Invoice.objects.create(**fields)


def pdf_text(content: bytes) -> str:
    reader = PdfReader(io.BytesIO(content))
    text = " ".join(page.extract_text() or "" for page in reader.pages)
    return " ".join(text.split())  # normalise whitespace


class InvoiceTimeAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="admin", password="pw")
        self.client.force_authenticate(self.user)

    # --- create -------------------------------------------------------
    def test_create_with_both_times(self):
        r = self.client.post(INVOICES_URL, payload(check_in_time="15:45", check_out_time="16:00"), format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, r.data)
        self.assertEqual(r.data["check_in_time"], "15:45:00")
        self.assertEqual(r.data["check_out_time"], "16:00:00")
        inv = Invoice.objects.get(pk=r.data["id"])
        self.assertEqual(inv.check_in_time, datetime.time(15, 45))
        self.assertEqual(inv.check_out_time, datetime.time(16, 0))

    def test_create_without_times_is_null(self):
        r = self.client.post(INVOICES_URL, payload(), format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, r.data)
        self.assertIsNone(r.data["check_in_time"])
        self.assertIsNone(r.data["check_out_time"])

    def test_create_with_explicit_null_times(self):
        r = self.client.post(INVOICES_URL, payload(check_in_time=None, check_out_time=None), format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, r.data)
        self.assertIsNone(r.data["check_in_time"])

    def test_create_with_only_one_time(self):
        r = self.client.post(INVOICES_URL, payload(check_in_time="09:30"), format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, r.data)
        self.assertEqual(r.data["check_in_time"], "09:30:00")
        self.assertIsNone(r.data["check_out_time"])

    def test_empty_string_time_rejected(self):
        r = self.client.post(INVOICES_URL, payload(check_in_time=""), format="json")
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("check_in_time", r.data)

    def test_invalid_time_rejected(self):
        for bad in ["25:00", "abc", "12:60"]:
            r = self.client.post(INVOICES_URL, payload(check_out_time=bad), format="json")
            self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST, bad)
            self.assertIn("check_out_time", r.data)

    # --- same-day validation -----------------------------------------
    def test_same_day_checkout_before_checkin_rejected(self):
        r = self.client.post(
            INVOICES_URL,
            payload(check_out="2026-12-08", check_in_time="15:00", check_out_time="10:00"),
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("check_out_time", r.data)

    def test_same_day_equal_times_rejected(self):
        r = self.client.post(
            INVOICES_URL,
            payload(check_out="2026-12-08", check_in_time="15:00", check_out_time="15:00"),
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_same_day_checkout_after_checkin_allowed(self):
        r = self.client.post(
            INVOICES_URL,
            payload(check_out="2026-12-08", check_in_time="10:00", check_out_time="18:00"),
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, r.data)

    def test_next_day_earlier_clock_time_allowed(self):
        # 3:45 PM -> next day 11:00 AM is a normal overnight stay
        r = self.client.post(INVOICES_URL, payload(check_in_time="15:45", check_out_time="11:00"), format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED, r.data)

    # --- update -------------------------------------------------------
    def test_put_adds_times(self):
        inv = make_invoice(invoice_number="UPD-1")
        r = self.client.put(
            f"{INVOICES_URL}{inv.pk}/",
            payload(invoice_number="UPD-1", check_in_time="14:00", check_out_time="12:00"),
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_200_OK, r.data)
        inv.refresh_from_db()
        self.assertEqual(inv.check_in_time, datetime.time(14, 0))
        self.assertFalse(inv.pdf_generated)  # edit forces PDF regeneration

    def test_patch_clears_times(self):
        inv = make_invoice(invoice_number="UPD-2", check_in_time=datetime.time(14, 0))
        r = self.client.patch(f"{INVOICES_URL}{inv.pk}/", {"check_in_time": None}, format="json")
        self.assertEqual(r.status_code, status.HTTP_200_OK, r.data)
        inv.refresh_from_db()
        self.assertIsNone(inv.check_in_time)

    def test_patch_validates_against_saved_values(self):
        inv = make_invoice(
            invoice_number="UPD-3",
            check_out=datetime.date(2026, 12, 8),
            check_in_time=datetime.time(15, 0),
        )
        r = self.client.patch(f"{INVOICES_URL}{inv.pk}/", {"check_out_time": "09:00"}, format="json")
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_requires_auth(self):
        self.client.force_authenticate(None)
        r = self.client.post(INVOICES_URL, payload(check_in_time="15:45"), format="json")
        self.assertEqual(r.status_code, status.HTTP_401_UNAUTHORIZED)


class InvoiceTimePDFTemplateTests(APITestCase):
    """Render the template directly and check the two Stay Details rows."""

    def render(self, invoice):
        return get_template("invoices/invoice_pdf.html").render({
            "invoice": invoice,
            "check_in_time": "12:00 PM",
            "check_out_time": "11:00 AM",
            "rooms_list": [],
        })

    def test_both_times(self):
        html = self.render(make_invoice(check_in_time=datetime.time(15, 45), check_out_time=datetime.time(16, 0)))
        self.assertIn("08 Dec 2026, 03:45 PM", html)
        self.assertIn("09 Dec 2026, 04:00 PM", html)
        self.assertNotIn("at 12:00 PM", html)

    def test_only_checkin_time(self):
        html = self.render(make_invoice(check_in_time=datetime.time(15, 45)))
        self.assertIn("08 Dec 2026, 03:45 PM", html)
        self.assertIn("Wed, 09 Dec 2026", html)
        self.assertIn("at 11:00 AM", html)

    def test_no_times_unchanged_format(self):
        html = self.render(make_invoice())
        self.assertIn("Tue, 08 Dec 2026", html)
        self.assertIn("at 12:00 PM", html)
        self.assertIn("at 11:00 AM", html)

    def test_midnight_and_noon(self):
        html = self.render(make_invoice(check_in_time=datetime.time(0, 0), check_out_time=datetime.time(12, 0)))
        self.assertIn("08 Dec 2026, 12:00 AM", html)
        self.assertIn("09 Dec 2026, 12:00 PM", html)


class InvoiceTimePDFDownloadTests(APITestCase):
    """End-to-end through the real download endpoints, reading text out of the PDF."""

    def setUp(self):
        self.user = get_user_model().objects.create_user(username="admin", password="pw")
        self.client.force_authenticate(self.user)
        hs = HotelSettings.get_settings()
        hs.check_in_time = datetime.time(12, 0)
        hs.check_out_time = datetime.time(11, 0)
        hs.save()
        # Never upload test PDFs to Cloudinary
        field = Invoice._meta.get_field("pdf_file")
        patcher = mock.patch.object(field, "storage", InMemoryStorage())
        patcher.start()
        self.addCleanup(patcher.stop)

    def download(self, invoice):
        # Call the view directly: Django 4.2's test client crashes on Python 3.14
        # when it copies template contexts (django/template/context.py __copy__).
        from rest_framework.test import APIRequestFactory, force_authenticate
        from bookings.views import InvoiceViewSet
        req = APIRequestFactory().get(f"{INVOICES_URL}{invoice.pk}/download/")
        force_authenticate(req, user=self.user)
        r = InvoiceViewSet.as_view({"get": "download"})(req, pk=invoice.pk)
        self.assertEqual(r.status_code, 200, getattr(r, "data", None))
        self.assertEqual(r["Content-Type"], "application/pdf")
        return pdf_text(r.content)

    def test_pdf_with_both_times(self):
        text = self.download(make_invoice(check_in_time=datetime.time(15, 45), check_out_time=datetime.time(16, 0)))
        self.assertIn("Check-in: 08 Dec 2026, 03:45 PM", text)
        self.assertIn("Check-out: 09 Dec 2026, 04:00 PM", text)

    def test_pdf_without_times(self):
        text = self.download(make_invoice())
        self.assertIn("Check-in: Tue, 08 Dec 2026 at 12:00 PM", text)
        self.assertIn("Check-out: Wed, 09 Dec 2026 at 11:00 AM", text)

    def test_pdf_with_one_time(self):
        text = self.download(make_invoice(check_out_time=datetime.time(16, 0)))
        self.assertIn("Check-in: Tue, 08 Dec 2026 at 12:00 PM", text)
        self.assertIn("Check-out: 09 Dec 2026, 04:00 PM", text)

    def test_stored_pdf_generation_path(self):
        from bookings.utils import generate_invoice_pdf
        inv = make_invoice(check_in_time=datetime.time(15, 45), check_out_time=datetime.time(16, 0))
        self.assertTrue(generate_invoice_pdf(inv))
        inv.refresh_from_db()
        self.assertTrue(inv.pdf_generated)
        with inv.pdf_file.open("rb") as f:
            text = pdf_text(f.read())
        self.assertIn("Check-in: 08 Dec 2026, 03:45 PM", text)
        self.assertIn("Check-out: 09 Dec 2026, 04:00 PM", text)
