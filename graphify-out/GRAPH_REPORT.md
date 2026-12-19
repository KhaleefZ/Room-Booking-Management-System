# Graph Report - RBMS  (2026-12-19)

## Corpus Check
- 181 files · ~56,981 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 5, .css 4, .example 1)

## Summary
- 899 nodes · 1739 edges · 109 communities (38 shown, 71 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 88 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8febf12e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- admin/src/App.jsx
- BookingPage.jsx
- HotelSettings
- django_db
- Room
- bookings/views.py
- django_apps
- Booking
- test_pdf.py
- RBMS — Room Booking & Management System
- .get_settings
- dependencies
- dependencies
- reports/views.py
- devDependencies
- devDependencies
- PromoCode
- payments/views.py
- Tasks
- HotelSettingsAdmin
- bookings/migrations/0001_initial.py
- RESTful Endpoints
- Correctness Properties
- Requirements Document: Invoice Management Tab for RBMS Admin Dashboard
- Requirements
- 0005_invoice_pdf_file.py
- bookings/migrations/0001_initial.py
- 0003_guest_address_guest_extra_bed.py
- 0005_alter_guest_id_number.py
- admin/package.json
- public/package.json
- bookings/tests.py
- 0007_invoice_breakdown.py
- Design Document: Invoice Management Tab for RBMS Admin Dashboard
- Low-Level Implementation Details
- 0002_alter_guest_full_name_alter_guest_phone.py
- scripts
- scripts
- Components and Interfaces
- Data Models
- backend/package.json
- React + Vite
- React + Vite
- Error Handling
- Non-Functional Requirements Addressed
- Testing Strategy
- 0009_invoice_check_in_time_invoice_check_out_time.py
- 0006_alter_room_room_type.py
- 0003_hotelsettings_hotel_address_and_more.py
- @headlessui/react@^2.2.10
- eslint-plugin-react-refresh@^0.5.2
- @tailwindcss/forms@^0.5.11
- react-hot-toast@^2.6.0
- eslint@^10.2.1
- react-datepicker@^9.1.0
- react-router-dom@^6.30.3
- eslint@^10.2.1
- tailwindcss@^3.4.19
- @tailwindcss/forms@^0.5.11
- @types/react-dom@^19.2.3
- Requirement 1: Manual Invoice Creation with Auto-Incrementing Invoice Numbers
- Requirement 5: Automatic Utilities Amount Calculation
- Requirement 6: Automatic GST Calculation Based on Hotel Settings
- Requirement 7: Price Breakdown and Calculation Display
- Requirement 8: Invoice Status Lifecycle Management
- Requirement 9: Frontend Invoice List and Filtering
- Requirement 11: Frontend Invoice Detail and Preview View
- Requirement 12: Backend API Endpoint for Invoice Creation
- Requirement 14: Backend API Endpoint for Invoice Status Update
- Requirement 15: Backend API Endpoint for Invoice Deletion (Draft Only)
- Requirement 16: Backend Invoice Model Extension
- Requirement 18: Backend Serializer for Invoice API Responses
- Requirement 19: Invoice PDF Generation Capability
- Requirement 20: Invoice Search and Export Capability
- Requirement 22: Invoice Email Delivery to Guests
- Requirement 2: Customer Information Entry with Data Validation
- Requirement 4: Line Items for Utilities and Services
- guests/migrations/0001_initial.py
- promos/migrations/0001_initial.py
- 0002_room_address_room_extra_bed.py
- 0003_alter_room_room_type.py
- 0004_alter_room_status.py
- 0005_alter_amenity_options_amenity_amenity_type.py
- 0002_alter_hotelsettings_admin_email_template.py
- CLAUDE.md
- postcss@^8.5.14
- @types/react-dom@^19.2.3

## God Nodes (most connected - your core abstractions)
1. `HotelSettings` - 30 edges
2. `Booking` - 26 edges
3. `Spinner()` - 25 edges
4. `Requirements` - 23 edges
5. `Room` - 20 edges
6. `App()` - 19 edges
7. `InvoiceTimeAPITests` - 17 edges
8. `BookingViewSet` - 17 edges
9. `RoomViewSet` - 16 edges
10. `BookingPage()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Phase 3: Backend Async Tasks - PDF & Email` --references--> `generate_invoice_pdf()`  [INFERRED]
  .kiro/specs/invoice-management/tasks.md → backend/bookings/utils.py
- `Phase 4: Frontend State Management` --references--> `Invoice`  [INFERRED]
  .kiro/specs/invoice-management/tasks.md → backend/bookings/invoice_model.py
- `ExportCSVView` --uses--> `Booking`  [INFERRED]
  backend/reports/views.py → backend/bookings/models.py
- `ExportCSVView` --uses--> `HotelSettings`  [INFERRED]
  backend/reports/views.py → backend/settings_app/models.py
- `OccupancyReportView` --uses--> `Booking`  [INFERRED]
  backend/reports/views.py → backend/bookings/models.py

## Import Cycles
- None detected.

## Communities (109 total, 71 thin omitted)

### Community 0 - "admin/src/App.jsx"
Cohesion: 0.05
Nodes (80): login(), checkoutBooking(), createBooking(), downloadInvoice(), getBooking(), getBookings(), updateBooking(), updateBookingStatus() (+72 more)

### Community 1 - "BookingPage.jsx"
Cohesion: 0.09
Nodes (36): createBooking(), createPaymentOrder(), verifyPayment(), client, sendContactMessage(), checkIdExists(), validatePromo(), getRoom() (+28 more)

### Community 2 - "HotelSettings"
Cohesion: 0.22
Nodes (8): HotelSettings, Meta, HotelSettingsSerializer, Meta, PublicHotelSettingsSerializer, Meta, HotelSettingsView, PublicHotelSettingsView

### Community 3 - "django_db"
Cohesion: 0.18
Nodes (5): Migration, Migration, Migration, Migration, Migration

### Community 4 - "Room"
Cohesion: 0.07
Nodes (23): AmenityAdmin, RoomAdmin, RoomPhotoInline, Amenity, Meta, Room, Meta, RoomType (+15 more)

### Community 5 - "bookings/views.py"
Cohesion: 0.06
Nodes (24): Invoice, BookingCreateSerializer, BookingDetailSerializer, Meta, BookingListSerializer, Meta, BookingStatusUpdateSerializer, InvoiceSerializer (+16 more)

### Community 6 - "django_apps"
Cohesion: 0.08
Nodes (8): BookingsConfig, ContactsConfig, GuestsConfig, PaymentsConfig, PromosConfig, ReportsConfig, RoomsConfig, SettingsAppConfig

### Community 7 - "Booking"
Cohesion: 0.14
Nodes (4): Booking, Meta, Status, cancel_expired_bookings()

### Community 9 - "RBMS — Room Booking & Management System"
Cohesion: 0.09
Nodes (21): 1. Clone the repository, 2. Backend setup, 3. Environment variables, 4. Database setup, 5. Run migrations and create superuser, 6. Start all services, 7. Frontend setup, Admin Dashboard (`frontend/admin/`) (+13 more)

### Community 10 - ".get_settings"
Cohesion: 0.26
Nodes (5): generate_invoice_pdf(), _render_html_template(), send_admin_notification(), send_booking_confirmation(), send_checkout_invoice()

### Community 11 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, axios@^1.16.0, date-fns@^4.1.0, lucide-react@^1.14.0, react@^19.2.5, react-dom@^19.2.5, react-router-dom@^6.30.3, recharts@^3.8.1 (+8 more)

### Community 12 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, axios@^1.16.0, date-fns@^4.1.0, @headlessui/react@^2.2.10, react@^19.2.5, react-dom@^19.2.5, react-hot-toast@^2.6.0, @tanstack/react-query@^5.100.9 (+9 more)

### Community 13 - "reports/views.py"
Cohesion: 0.21
Nodes (4): ExportCSVView, OccupancyReportView, _parse_date_params(), RevenueReportView

### Community 14 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, autoprefixer@^10.5.0, eslint-plugin-react-hooks@^7.1.1, globals@^17.5.0, tailwindcss@^3.4.19, @types/react@^19.2.14, vite@^8.0.10, @vitejs/plugin-react@^6.0.1 (+7 more)

### Community 15 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, @eslint/js@^10.0.1, eslint-plugin-react-hooks@^7.1.1, eslint-plugin-react-refresh@^0.5.2, globals@^17.5.0, @types/react@^19.2.14, vite@^8.0.10, @vitejs/plugin-react@^6.0.1 (+7 more)

### Community 16 - "PromoCode"
Cohesion: 0.07
Nodes (16): BookingAdmin, ContactMessageAdmin, ContactMessage, Meta, ContactMessageSerializer, Meta, ContactMessageViewSet, PromoCodeAdmin (+8 more)

### Community 17 - "payments/views.py"
Cohesion: 0.21
Nodes (4): CreateOrderView, get_razorpay_client(), VerifyPaymentView, WebhookView

### Community 18 - "Tasks"
Cohesion: 0.17
Nodes (11): Implementation Plan: Invoice Management Feature, Notes, Overview, Phase 1: Database Models & Foundation, Phase 2: Backend API - Serializers & Views, Phase 3: Backend Async Tasks - PDF & Email, Phase 5: Frontend Components, Phase 6: Frontend-Backend Integration (+3 more)

### Community 21 - "RESTful Endpoints"
Cohesion: 0.18
Nodes (11): 1. Create Invoice, 2. List Invoices (Paginated, Filtered), 3. Retrieve Invoice Detail, 4. Update Invoice Status, 5. Delete Invoice (Draft Only), 6. Generate PDF, 7. Export Invoices as CSV, API Design (+3 more)

### Community 22 - "Correctness Properties"
Cohesion: 0.18
Nodes (11): Correctness Properties, Property 10: PDF Determinism, Property 1: Price Calculation Round-Trip, Property 2: Invoice Number Uniqueness, Property 3: Invoice Immutability After Generation, Property 4: GST Calculation Correctness, Property 5: Line Items Sum Consistency, Property 6: Status Transition Validity (+3 more)

### Community 23 - "Requirements Document: Invoice Management Tab for RBMS Admin Dashboard"
Cohesion: 0.18
Nodes (10): Common Acceptance Criteria Patterns (Testing Guidance), Compliance and Audit Trail, Data Integrity and Backup, Glossary, Integration Test Recommendations, Introduction, Non-Functional Requirements, Performance and Scalability (+2 more)

### Community 24 - "Requirements"
Cohesion: 0.18
Nodes (11): Acceptance Criteria, Acceptance Criteria, Acceptance Criteria, Acceptance Criteria, Acceptance Criteria, Requirement 10: Frontend Invoice Creation Form UI, Requirement 13: Backend API Endpoint for Invoice Retrieval, Requirement 17: Backend LineItem Model for Invoice Line Items (+3 more)

### Community 26 - "bookings/migrations/0001_initial.py"
Cohesion: 0.29
Nodes (3): Migration, Migration, Migration

### Community 29 - "admin/package.json"
Cohesion: 0.22
Nodes (8): @tanstack/react-query@^5.100.9, @eslint/js@^10.0.1, @eslint/js, @tanstack/react-query, name, private, type, version

### Community 30 - "public/package.json"
Cohesion: 0.22
Nodes (8): autoprefixer@^10.5.0, postcss@^8.5.14, autoprefixer, postcss, name, private, type, version

### Community 31 - "bookings/tests.py"
Cohesion: 0.07
Nodes (7): InvoiceTimeAPITests, InvoiceTimePDFDownloadTests, InvoiceTimePDFTemplateTests, make_invoice(), payload(), pdf_text(), Migration

### Community 34 - "Design Document: Invoice Management Tab for RBMS Admin Dashboard"
Cohesion: 0.29
Nodes (6): Architecture, Data Flow: Invoice Creation Workflow, Design Document: Invoice Management Tab for RBMS Admin Dashboard, Key Design Goals, Overview, Summary

### Community 35 - "Low-Level Implementation Details"
Cohesion: 0.33
Nodes (6): Invoice Number Generation Algorithm, Low-Level Implementation Details, Parser and Pretty Printer, PDF Generation (Async Task), Price Calculation Functions, Validation Functions

### Community 37 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, dev, lint, preview

### Community 38 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, dev, lint, preview

### Community 39 - "Components and Interfaces"
Cohesion: 0.40
Nodes (5): Component Hierarchy, Components and Interfaces, Frontend Components, Key Component Interfaces, State Management (Zustand)

### Community 40 - "Data Models"
Cohesion: 0.40
Nodes (5): Data Models, Database Constraints and Indexes, Invoice Model (Extended), LineItem Model (NEW), Migration Strategy

### Community 41 - "backend/package.json"
Cohesion: 0.67
Nodes (3): dependencies, lucide-react@^1.14.0, lucide-react

### Community 42 - "React + Vite"
Cohesion: 0.50
Nodes (3): Expanding the ESLint configuration, React Compiler, React + Vite

### Community 44 - "React + Vite"
Cohesion: 0.50
Nodes (3): Expanding the ESLint configuration, React Compiler, React + Vite

### Community 45 - "Error Handling"
Cohesion: 0.50
Nodes (4): Backend Error Handling Strategy, Common Errors, Error Handling, Logging Strategy

### Community 46 - "Non-Functional Requirements Addressed"
Cohesion: 0.50
Nodes (4): Data Integrity, Non-Functional Requirements Addressed, Performance, Scalability

### Community 47 - "Testing Strategy"
Cohesion: 0.50
Nodes (4): Integration Tests, Property-Based Tests, Testing Strategy, Unit Tests

## Knowledge Gaps
- **71 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `recharts` connect `admin/src/App.jsx` to `dependencies`, `admin/package.json`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `HotelSettings` (e.g. with `Booking` and `generate_invoice_pdf()`) actually correct?**
  _`HotelSettings` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Should `admin/src/App.jsx` be split into smaller, more focused modules?**
  _Cohesion score 0.05126452494873548 - nodes in this community are weakly interconnected._
- **Why does `HotelSettings` connect `HotelSettings` to `bookings/views.py`, `Booking`, `test_pdf.py`, `.get_settings`, `reports/views.py`, `HotelSettingsAdmin`, `bookings/tests.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `Booking` (e.g. with `HotelSettings` and `cancel_expired_bookings()`) actually correct?**
  _`Booking` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `BookingPage.jsx` be split into smaller, more focused modules?**
  _Cohesion score 0.08653353814644137 - nodes in this community are weakly interconnected._
- **Why does `Room` connect `Room` to `test_pdf.py`, `reports/views.py`, `bookings/views.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._