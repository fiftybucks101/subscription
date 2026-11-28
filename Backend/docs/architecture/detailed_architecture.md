# Game Hub — Project Architecture & Development Roadmap

**Project Type:** Digital Gaming Products E-Commerce Platform
**Architecture:** Modular Monolith
**Backend:** FastAPI
**Frontend:** Next.js + React + TypeScript
**Database:** PostgreSQL
**Development Approach:** Incremental, Phase-Based Development

---

# 1. Project Goal

Build a modern digital gaming products store named **Game Hub**.

The website will provide a platform where customers can:

- Browse gaming products.
- Search for products.
- Filter products by category and other options.
- View product details.
- Create an account.
- Add products to a shopping cart.
- Purchase digital products.
- View their orders.
- Receive their purchased digital products.

Administrators can manage products, customers, orders and other store operations.

The goal is not only to build an e-commerce website.

The goal is to understand how a modern web application works.

We will study the full process:

```text
User Action
    |
    v
Frontend
    |
    v
HTTP Request
    |
    v
Backend
    |
    v
Business Logic
    |
    v
Database
    |
    v
Backend Response
    |
    v
Frontend Update
```

## 1.1 Main Development Principles

We will follow these principles:

1. Use a modular architecture.
2. Keep the project structure clear.
3. Divide large features into small tasks.
4. Build and test one feature at a time.
5. Use modern and supported technologies.
6. Keep the backend and frontend separate.
7. Reuse components and services where possible.
8. Avoid unnecessary complexity.
9. Use AI as a development assistant.
10. Understand the code before we add more features.

## 1.2 Development Approach

For each major feature, follow this sequence:

```text
Requirement Analysis
        |
        v
Backend Development
        |
        v
Backend Testing
        |
        v
Frontend Development
        |
        v
Frontend Testing
        |
        v
Backend-Frontend Integration
        |
        v
Feature Verification
```

We will not build the complete application in one step.

We will add features in small increments.

---

# 2. Architecture Philosophy

Game Hub will use a **Modular Monolith** architecture.

The backend will run as one application.

The frontend will run as a separate application.

Each application will have its own modules and responsibilities.

```text
                       GAME HUB
                          |
              +-----------+-----------+
              |                       |
              v                       v
           FRONTEND                BACKEND
              |                       |
          Next.js                  FastAPI
              |                       |
          React UI              Feature Modules
              |                       |
         TypeScript             Business Logic
              |                       |
          API Layer              PostgreSQL
              |
              +-------- HTTP --------+
```

## 2.1 Why Modular Monolith?

A modular monolith keeps related code inside separate feature modules.

For example:

```text
products/
users/
auth/
cart/
orders/
payments/
reviews/
coupons/
notifications/
```

Each module has a clear responsibility.

This structure provides the following benefits:

- Easy code navigation.
- Clear feature boundaries.
- Easier testing.
- Easier maintenance.
- Less dependency between features.
- Easier development with AI coding agents.

We will not start with microservices.

Microservices add more deployment, communication and monitoring work.

We do not need this complexity at the start.

We can separate a module into another service if the project needs it later.

---

# 3. Technology Stack

We will use modern technologies that have a strong ecosystem.

We will select stable and compatible versions during project setup.

## 3.1 Backend Technology

| Technology     | Purpose                      |
| -------------- | ---------------------------- |
| Python         | Backend programming language |
| FastAPI        | REST API framework           |
| SQLAlchemy 2.x | Database ORM                 |
| PostgreSQL     | Relational database          |
| Alembic        | Database migrations          |
| Pydantic       | Data validation              |
| Pytest         | Backend testing              |
| HTTPX          | API testing                  |

The backend will follow a modular structure.

## 3.2 Frontend Technology

| Technology         | Purpose                  |
| ------------------ | ------------------------ |
| Next.js App Router | Frontend framework       |
| React              | UI components            |
| TypeScript         | Type safety              |
| Tailwind CSS       | Styling                  |
| shadcn/ui          | Reusable UI components   |
| Radix UI           | Accessible UI primitives |
| TanStack Query     | API data and caching     |
| Zustand            | Client-side state        |
| React Hook Form    | Form management          |
| Zod                | Data validation          |
| Motion             | Animations               |
| Lucide React       | Icons                    |
| Sonner             | Notifications            |

## 3.3 Testing Technology

| Technology            | Purpose                      |
| --------------------- | ---------------------------- |
| Vitest                | Frontend unit tests          |
| React Testing Library | Component tests              |
| Playwright            | Browser and end-to-end tests |
| Pytest                | Backend tests                |

## 3.4 Development Tools

| Purpose                      |
| ---------------------------- |
| Code editor                  |
| Version control              |
| Source code management       |
| Frontend package manager     |
| Python dependency management |
| API testing                  |
| Frontend debugging           |
| Application containers       |
|                              |

## 3.5 Technology Selection Rules

We will follow these rules:

1. Use Next.js App Router for application routing.
2. Use TypeScript for application code.
3. Use Tailwind CSS for styling.
4. Use shadcn/ui for reusable UI components.
5. Use TanStack Query for server data.
6. Use Zustand for client-side state.
7. Use Zod for validation.
8. Use Motion only when an animation adds value.
9. Use Playwright for important user workflows.

We will not install every available library at the beginning.

We will add a library when a feature needs it.

---

# 4. System Architecture

Game Hub will have three main parts.

1. Frontend.
2. Backend.
3. Database.

## 4.1 Frontend Architecture

The frontend will use Next.js and React.

Its main responsibilities are:

- Display pages.
- Display product information.
- Handle user actions.
- Validate forms.
- Manage UI state.
- Send API requests.
- Display API responses.
- Show loading and error states.

The frontend will not own important business rules.

For example, the frontend can display a cart total.

However, the backend must calculate and verify the final order total.

## 4.2 Backend Architecture

The backend will use FastAPI.

Its main responsibilities are:

- Process API requests.
- Validate business operations.
- Authenticate users.
- Check user permissions.
- Manage products.
- Manage carts.
- Create orders.
- Process payments.
- Manage digital product delivery.
- Communicate with PostgreSQL.

The backend will remain the source of truth for business data.

## 4.3 Database Architecture

PostgreSQL will store application data.

Initial data groups:

```text
Users
Products
Categories
Product Variants
Carts
Cart Items
Orders
Order Items
Payments
Digital Deliveries
Reviews
Coupons
```

The exact database tables will be designed when we implement each feature.

We will not create all tables at the beginning.

---

# 5. Backend Architecture

We will keep the backend modular.

Each feature will have its own module.

We will also use a four-layer structure inside feature modules.

## 5.1 Four-Layer Architecture

```text
             API REQUEST
                  |
                  v
              Router
                  |
                  v
              Service
                  |
                  v
             Repository
                  |
                  v
               Model
                  |
                  v
             PostgreSQL
```

### Router Layer

The router receives HTTP requests.

Its responsibilities:

- Define API endpoints.
- Receive request data.
- Call service functions.
- Return HTTP responses.
- Apply endpoint dependencies.

### Service Layer

The service contains business logic.

Its responsibilities:

- Process business rules.
- Validate business operations.
- Coordinate repositories.
- Handle feature workflows.
- Raise suitable application errors.

### Repository Layer

The repository communicates with the database.

Its responsibilities:

- Create database records.
- Read database records.
- Update database records.
- Delete database records.
- Run database queries.

### Model and Schema Layer

Models define database tables.

Schemas define request and response data.

We will keep database models and API schemas separate.

## 5.2 Backend Project Structure

```text
backend/
│
├── app/
│   │
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   ├── exceptions.py
│   │   └── logging.py
│   │
│   ├── db/
│   │   ├── base.py
│   │   ├── session.py
│   │   └── migrations/
│   │
│   ├── products/
│   │   ├── router.py
│   │   ├── service.py
│   │   ├── repository.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── dependencies.py
│   │
│   ├── categories/
│   │   ├── router.py
│   │   ├── service.py
│   │   ├── repository.py
│   │   ├── models.py
│   │   └── schemas.py
│   │
│   └── ...
│
├── tests/
│   ├── conftest.py
│   ├── unit/
│   └── integration/
│
├── alembic.ini
├── pyproject.toml
└── .env
```

The structure will grow as we add features.

We will create a module only when its feature enters development.

## 5.3 Backend Development Rules

1. Keep routers small.
2. Keep business logic inside services.
3. Keep database queries inside repositories.
4. Keep schemas separate from models.
5. Use dependency injection.
6. Use SQLAlchemy sessions through dependencies.
7. Use Alembic for database changes.
8. Write tests for important operations.
9. Avoid unnecessary database queries.
10. Keep feature dependencies clear.

---

# 6. Frontend Architecture

The frontend will use a feature-based modular structure.

We will not place all components inside one large directory.

Each feature will have its own components, API functions, hooks, schemas and types when required.

## 6.1 Frontend Responsibilities

The frontend must:

- Display a responsive website.
- Support desktop, tablet and mobile screens.
- Provide a good shopping experience.
- Communicate with FastAPI.
- Display API errors.
- Handle loading states.
- Protect private pages through server-side checks.
- Support search and filtering.
- Support shopping cart operations.

## 6.2 Frontend Project Structure

```text
frontend/
│
├── public/
│   ├── images/
│   ├── icons/
│   └── assets/
│
├── src/
│   │
│   ├── app/
│   │   ├── (store)/
│   │   │   ├── page.tsx
│   │   │   ├── products/
│   │   │   ├── categories/
│   │   │   └── cart/
│   │   │
│   │   ├── (auth)/
│   │   │   ├── login/
│   │   │   └── register/
│   │   │
│   │   ├── checkout/
│   │   ├── account/
│   │   ├── admin/
│   │   ├── api/
│   │   ├── layout.tsx
│   │   └── globals.css
│   │
│   ├── components/
│   │   ├── ui/
│   │   ├── layout/
│   │   └── shared/
│   │
│   ├── features/
│   │   ├── products/
│   │   │   ├── components/
│   │   │   ├── api/
│   │   │   ├── hooks/
│   │   │   ├── schemas/
│   │   │   └── types/
│   │   │
│   │   ├── auth/
│   │   ├── cart/
│   │   ├── orders/
│   │   ├── payments/
│   │   └── reviews/
│   │
│   ├── lib/
│   │   ├── api/
│   │   ├── utils/
│   │   └── config/
│   │
│   ├── stores/
│   ├── hooks/
│   └── types/
│
├── tests/
├── package.json
└── tsconfig.json
```

This is the target structure.

We will create directories when we need them.

We will not create empty folders only to match the architecture.

## 6.3 Frontend Module Responsibilities

### App

The App Router contains application routes and layouts.

It connects pages to feature components.

### Components

This directory contains shared UI components.

Examples:

- Navigation bar.
- Footer.
- Buttons.
- Dialogs.
- Product cards.
- Loading indicators.

### Features

This directory contains feature-specific code.

For example, the products feature contains its product components and API functions.

### Lib

This directory contains shared utilities and application configuration.

### Stores

This directory contains shared client-side state.

For example, Zustand can manage cart UI state.

### Hooks

This directory contains reusable React hooks.

We will avoid putting feature-specific hooks here when they belong inside a feature module.

---

# 7. API Communication Architecture

The frontend and backend will communicate through REST APIs.

```text
Next.js Frontend
       |
       v
API Layer
       |
       v
HTTP Request
       |
       v
FastAPI Router
       |
       v
Service
       |
       v
Repository
       |
       v
PostgreSQL
```

## 7.1 API Rules

1. Use JSON for normal API communication.
2. Use consistent API response formats.
3. Use suitable HTTP status codes.
4. Validate request data.
5. Handle API errors.
6. Keep API URLs in configuration.
7. Avoid hard-coded API URLs inside components.
8. Define TypeScript types for API data.

## 7.2 API Type Safety

FastAPI provides an OpenAPI specification.

We can use this specification to generate TypeScript API types.

This will reduce errors between the frontend and backend.

For example:

```text
FastAPI Schemas
       |
       v
OpenAPI Specification
       |
       v
TypeScript Types
       |
       v
Next.js Frontend
```

We will introduce this when the first APIs are ready.

## 7.3 Authentication Architecture

Authentication must use a secure design.

We will not store sensitive authentication tokens in localStorage.

We will evaluate an HTTP-only cookie and server-side session approach.

The final design must support:

- Login.
- Logout.
- Protected routes.
- User roles.
- Token or session validation.
- Secure communication.

The backend will remain responsible for authentication and authorization.

The frontend will not be trusted to enforce permissions.

---

# 8. Product Domain

Game Hub will sell digital gaming products.

This affects the product design.

A normal e-commerce product often has physical properties such as weight and shipping information.

A digital product can have different properties.

Possible product categories:

```text
Game Gift Cards
Gaming Subscriptions
Game Keys
In-Game Currency
Gaming Wallet Top-ups
Digital Game Codes
```

Possible product information:

```text
id
name
description
price
category_id
platform
region
denomination
image_url
is_active
created_at
updated_at
```

These are initial examples.

We will finalize the fields during the product-model phase.

## 8.1 Digital Product Delivery

Digital products can require different delivery methods.

For example:

- Automatic delivery.
- Manual delivery.
- External account top-up.
- Digital code delivery.

We will not assume that every product uses the same delivery method.

We will design the delivery module after we understand the required product types.

---

# 9. Development Roadmap

The project will use small phases.

Each phase will have a clear goal and completion criteria.

We will not move to the next phase until the current phase works correctly.

The project will have four main development stages:

1. Foundation.
2. Core Store.
3. E-Commerce Operations.
4. Production Readiness.

---

# STAGE 1 — PROJECT FOUNDATION

# Phase 0 — Requirement Analysis

## Goal

Understand what Game Hub must do.

### Tasks

- Study the reference website.
- Identify the main website pages.
- Identify product categories.
- Identify customer workflows.
- Identify admin workflows.
- Identify digital product delivery methods.
- Define the first version of the product.
- Define project limitations.

### Deliverables

- Project requirements.
- Feature list.
- User flows.
- Initial API requirements.
- Initial database concepts.

### Completion Criteria

We understand the main purpose and scope of Game Hub.

---

# Phase 1 — Development Environment

## Goal

Prepare the development environment.

### Backend

- Create the Python project.
- Set up FastAPI.
- Set up environment variables.
- Set up application configuration.
- Create the initial application entry point.

### Frontend

- Install Node.js.
- Set up pnpm.
- Create the Next.js project.
- Enable TypeScript.
- Configure Tailwind CSS.
- Configure ESLint.
- Initialize shadcn/ui.
- Run the development server.

### Repository

```text
game-hub/
│
├── backend/
├── frontend/
├── docs/
├── .gitignore
└── README.md
```

### Completion Criteria

- Backend starts successfully.
- Frontend starts successfully.
- Both applications run locally.
- Git repository is ready.

---

# Phase 2 — Database Foundation

## Goal

Prepare PostgreSQL and database access.

### Tasks

1. Set up PostgreSQL.
2. Create the Game Hub database.
3. Install SQLAlchemy.
4. Configure database sessions.
5. Configure Alembic.
6. Create the base model.
7. Test the database connection.
8. Run the first migration.

### Learning Topics

- Database connections.
- SQLAlchemy sessions.
- ORM models.
- Primary keys.
- Foreign keys.
- Database migrations.

### Completion Criteria

- FastAPI connects to PostgreSQL.
- Alembic works.
- A test table can be created.
- Database operations work.

---

# Phase 3 — Frontend Foundation

## Goal

Understand the Next.js project structure.

### Tasks

1. Understand the App Router.
2. Understand React components.
3. Understand TypeScript basics.
4. Understand layouts and pages.
5. Understand server and client components.
6. Configure global styling.
7. Configure fonts.
8. Configure reusable UI components.
9. Create the initial application layout.

### Learning Topics

- JSX and TSX.
- Components.
- Props.
- State.
- Events.
- React hooks.
- Server components.
- Client components.
- TypeScript interfaces.

### Completion Criteria

- Next.js application works.
- A reusable component works.
- Global styles work.
- Application routing works.

---

# STAGE 2 — CORE STORE

# Phase 4 — Design System

## Goal

Create a consistent visual system.

We will use GameShop Nepal as a visual reference.

We will not copy its brand identity.

Game Hub will have its own design.

### Tasks

- Define brand colors.
- Define typography.
- Define spacing rules.
- Define border styles.
- Define shadows.
- Define button styles.
- Define card styles.
- Define responsive breakpoints.
- Customize shadcn/ui components.

### Components

```text
Button
Input
Card
Badge
Dialog
Dropdown
Tabs
Skeleton
Toast
```

### Completion Criteria

Shared components have a consistent design.

---

# Phase 5 — Website Layout

## Goal

Build the main website structure.

### Frontend Tasks

- Create navigation bar.
- Create desktop navigation.
- Create mobile navigation.
- Create search area.
- Create account menu.
- Create cart indicator.
- Create footer.
- Create page containers.

### Responsive Design

The website must support:

- Desktop.
- Tablet.
- Mobile.

### Completion Criteria

All main layout components work on different screen sizes.

---

# Phase 6 — Homepage

## Goal

Build the main Game Hub homepage.

### Sections

1. Hero section.
2. Featured products.
3. Popular categories.
4. Best-selling products.
5. Special offers.
6. Trust indicators.
7. Customer reviews.
8. Newsletter section.
9. Footer.

### Development Sequence

Build one section at a time.

```text
Hero
  |
  v
Categories
  |
  v
Featured Products
  |
  v
Best Sellers
  |
  v
Reviews
  |
  v
Footer
```

### Completion Criteria

- Homepage displays correctly.
- Components are reusable.
- Responsive layout works.
- No unnecessary duplication exists.

---

# Phase 7 — Product and Category Backend

## Goal

Build the product catalog API.

### Backend Tasks

1. Define product requirements.
2. Define category requirements.
3. Design database models.
4. Create migrations.
5. Create Pydantic schemas.
6. Create repositories.
7. Create services.
8. Create routers.
9. Implement CRUD operations.
10. Test the endpoints.

### Initial Product API

```http
POST   /products
GET    /products
GET    /products/{id}
PUT    /products/{id}
DELETE /products/{id}
```

### Initial Category API

```http
POST   /categories
GET    /categories
GET    /categories/{id}
PUT    /categories/{id}
DELETE /categories/{id}
```

### Completion Criteria

- Products can be created.
- Products can be retrieved.
- Products can be updated.
- Products can be deleted.
- Categories work.
- API validation works.
- Tests pass.

---

# Phase 8 — Product Listing Frontend

## Goal

Display products from the backend.

### Frontend Tasks

- Create product card.
- Create product grid.
- Create product listing page.
- Connect product API.
- Display product images.
- Display product prices.
- Display product categories.
- Add loading states.
- Add error states.
- Add empty states.

### Technologies

- React components.
- TypeScript.
- TanStack Query.
- Tailwind CSS.
- shadcn/ui.

### Completion Criteria

Products from PostgreSQL appear on the website.

---

# Phase 9 — Product Details

## Goal

Build individual product pages.

### Tasks

- Create product details route.
- Display product information.
- Display product images.
- Display platform.
- Display region.
- Display denomination or variant.
- Display price.
- Display availability.
- Add quantity or variant selection where applicable.

### Backend

Review the product details API.

Add variant endpoints if the product model requires them.

### Completion Criteria

Customers can view complete product information.

---

# Phase 10 — Search, Filtering and Pagination

## Goal

Improve product discovery.

### Search

- Search by product name.
- Search by description.

### Filters

- Category.
- Platform.
- Region.
- Price range.
- Product availability.

### Sorting

- Price: Low to High.
- Price: High to Low.
- Newest.
- Popularity, when reliable data is available.

### Pagination

Example:

```http
GET /products?page=1&limit=20
```

### Completion Criteria

- Search works.
- Filters work.
- Sorting works.
- Pagination works.
- URL query parameters represent shareable filter state where appropriate.

---

# STAGE 3 — E-COMMERCE OPERATIONS

# Phase 11 — User Management

## Goal

Create user management functionality.

### Backend

- User model.
- User schemas.
- User repository.
- User service.
- User router.
- User tests.

### User Information

Initial fields:

```text
id
name
email
password_hash
role
created_at
updated_at
```

### Frontend

- Registration page.
- User profile page.
- Account information form.

### Completion Criteria

Users can register and manage basic profile information.

---

# Phase 12 — Authentication

## Goal

Allow users to log in securely.

### Backend

- Password hashing.
- Login.
- Logout.
- Token or session handling.
- Current-user endpoint.
- Authentication dependencies.

### Frontend

- Login page.
- Registration integration.
- Logout action.
- Authentication state.
- Protected account pages.
- Form validation.

### Security Requirements

- Never store plain-text passwords.
- Use secure session or token handling.
- Validate authentication on the backend.
- Use secure cookies when the selected authentication design requires them.
- Protect private API endpoints.

### Completion Criteria

Users can register, log in, log out and access protected pages.

---

# Phase 13 — Authorization and Roles

## Goal

Control what each user can access.

### Initial Roles

```text
Customer
Admin
```

### Customer Permissions

- Browse products.
- Manage own cart.
- Create own orders.
- View own orders.
- Manage own profile.

### Admin Permissions

- Manage products.
- Manage categories.
- View orders.
- Update order status.
- Manage customers where authorized.

### Completion Criteria

- Customer permissions work.
- Admin permissions work.
- Unauthorized requests are rejected.
- Frontend navigation reflects user permissions.

---

# Phase 14 — Shopping Cart Backend

## Goal

Create persistent shopping cart functionality.

### Tasks

- Create cart model.
- Create cart item model.
- Define relationships.
- Create repositories.
- Create services.
- Create routers.
- Implement cart operations.
- Write tests.

### Cart Operations

```http
GET    /cart
POST   /cart/items
PUT    /cart/items/{id}
DELETE /cart/items/{id}
```

### Business Rules

- A user can manage their own cart.
- A product must be valid.
- Quantity must be valid.
- The backend must calculate cart totals.
- The backend must validate product availability.

### Completion Criteria

Cart operations work through the API.

---

# Phase 15 — Shopping Cart Frontend

## Goal

Build the customer cart experience.

### Tasks

- Add to cart.
- Remove from cart.
- Update quantity.
- Display cart items.
- Display subtotal.
- Display total.
- Display empty cart.
- Handle API errors.

### Technologies

- Zustand.
- TanStack Query.
- React components.
- TypeScript.

The backend remains the source of truth for cart data and prices.

Zustand will manage temporary UI state and provide a responsive interface.

### Completion Criteria

Customers can manage their shopping carts.

---

# Phase 16 — Checkout

## Goal

Create the checkout process.

### Initial Checkout Flow

```text
Cart
  |
  v
Review Items
  |
  v
Customer Information
  |
  v
Order Summary
  |
  v
Place Order
  |
  v
Order Created
```

### Backend

- Validate cart.
- Recheck product prices.
- Validate product availability.
- Calculate final total.
- Create order.
- Create order items.
- Handle database transactions.

### Frontend

- Checkout page.
- Order summary.
- Customer information.
- Form validation.
- Place order action.
- Error handling.

### Initial Payment

We will use a simulated payment flow first.

We will not connect a real payment provider yet.

### Completion Criteria

A valid cart can create an order.

---

# Phase 17 — Order Management

## Goal

Allow customers and administrators to manage orders.

### Customer

- View orders.
- View order details.
- View order status.

### Admin

- View all orders.
- View order details.
- Update order status.

### Initial Order Statuses

```text
pending
confirmed
processing
completed
cancelled
failed
```

The final statuses will depend on the payment and digital delivery workflows.

### Completion Criteria

Customers and administrators can access the correct order information.

---

# Phase 18 — Payment Integration

## Goal

Connect Game Hub to a real payment provider.

Possible providers:

- eSewa.
- Khalti.
- Other supported payment providers.

### Tasks

1. Study provider requirements.
2. Understand the payment workflow.
3. Configure provider credentials.
4. Create payment records.
5. Create payment requests.
6. Handle payment responses.
7. Verify payments on the backend.
8. Handle failed payments.
9. Handle duplicate callbacks.
10. Test the complete payment flow.

### Important Security Rules

- Never trust payment status from the browser.
- Verify payment with the provider.
- Validate callback data.
- Prevent duplicate payment processing.
- Keep payment credentials on the server.

### Completion Criteria

A valid payment can be verified by the backend.

---

# Phase 19 — Digital Product Delivery

## Goal

Deliver purchased digital products to customers.

This is an important Game Hub feature.

### Possible Delivery Types

1. Automatic digital code delivery.
2. Manual digital code delivery.
3. Account top-up.
4. External service fulfilment.

### Tasks

- Define delivery requirements.
- Define delivery methods.
- Create delivery records.
- Link delivery to order items.
- Implement delivery status.
- Implement admin delivery operations.
- Add customer delivery history.
- Add delivery notifications.

### Important Rules

- A customer must only access their own delivery data.
- A digital code must not be exposed before the correct payment and fulfilment conditions are met.
- The system must prevent duplicate code assignment.
- Delivery operations must be recorded.

### Completion Criteria

Purchased digital products can be delivered through the selected delivery methods.

---

# STAGE 4 — CUSTOMER AND ADMIN FEATURES

# Phase 20 — Customer Account

## Goal

Create a complete customer account area.

### Pages

```text
/account
/account/profile
/account/orders
/account/orders/{id}
/account/deliveries
/account/settings
```

### Features

- Profile management.
- Order history.
- Order details.
- Digital delivery history.
- Account settings.

### Completion Criteria

Customers can manage their accounts and view their purchases.

---

# Phase 21 — Admin Dashboard

## Goal

Create a management interface for administrators.

### Dashboard Sections

```text
Dashboard
  |
  +-- Products
  |
  +-- Categories
  |
  +-- Orders
  |
  +-- Customers
  |
  +-- Payments
  |
  +-- Digital Deliveries
```

### Features

- View dashboard statistics.
- Manage products.
- Manage categories.
- View orders.
- Update order status.
- Manage digital deliveries.
- View payment records.

We will add analytics only when the required data is available.

### Completion Criteria

Administrators can manage the main store operations.

---

# Phase 22 — Reviews and Ratings

## Goal

Allow customers to review products.

### Features

- Create review.
- Update review.
- Delete review.
- Display reviews.
- Display average rating.
- Validate review ownership.
- Prevent unauthorized reviews.

We can restrict reviews to customers who purchased the product.

### Completion Criteria

Review operations work correctly.

---

# Phase 23 — Coupons and Promotions

## Goal

Add discount functionality.

### Features

- Coupon creation.
- Coupon validation.
- Percentage discount.
- Fixed discount.
- Coupon expiry.
- Minimum purchase value.
- Usage limits.

The backend must calculate and validate every discount.

The frontend must not control the final discount amount.

### Completion Criteria

Valid coupons can be applied during checkout.

---

# Phase 24 — Notifications

## Goal

Notify customers about important events.

### Possible Notifications

- Registration confirmation.
- Order confirmation.
- Payment confirmation.
- Payment failure.
- Digital product delivery.
- Order status updates.

### Possible Delivery Channels

- Email.
- In-app notifications.

We will start with email notifications.

Other channels can be added later.

### Completion Criteria

Important customer events can trigger the correct notifications.

---

# STAGE 5 — QUALITY AND DEPLOYMENT

# Phase 25 — Frontend Quality

## Goal

Improve the complete frontend.

### Tasks

- Check mobile layouts.
- Check tablet layouts.
- Check desktop layouts.
- Fix broken layouts.
- Improve accessibility.
- Optimize images.
- Improve loading states.
- Improve error messages.
- Review page performance.
- Check browser compatibility.

### Completion Criteria

The frontend works correctly on supported devices.

---

# Phase 26 — Backend Quality and Security

## Goal

Prepare the backend for production.

### Tasks

- Review authentication.
- Review authorization.
- Review input validation.
- Review database queries.
- Review transaction handling.
- Review payment verification.
- Review digital delivery security.
- Review API error handling.
- Review logging.
- Test important workflows.

### Completion Criteria

Important business operations have suitable tests and security controls.

---

# Phase 27 — End-to-End Testing

## Goal

Test complete user workflows.

### Customer Workflow

```text
Register
   |
   v
Login
   |
   v
Browse Products
   |
   v
View Product
   |
   v
Add to Cart
   |
   v
Checkout
   |
   v
Payment
   |
   v
Order Confirmation
   |
   v
Digital Delivery
```

### Admin Workflow

```text
Admin Login
    |
    v
Manage Products
    |
    v
View Orders
    |
    v
Verify Payment
    |
    v
Manage Delivery
```

### Testing Tools

- Pytest.
- Vitest.
- React Testing Library.
- Playwright.

### Completion Criteria

Important customer and admin workflows pass end-to-end tests.

---

# Phase 28 — Docker and Deployment

## Goal

Prepare Game Hub for deployment.

### Tasks

1. Create backend Dockerfile.
2. Create frontend Dockerfile.
3. Configure Docker Compose.
4. Configure environment variables.
5. Configure PostgreSQL.
6. Configure production settings.
7. Configure HTTPS.
8. Configure domain.
9. Configure reverse proxy or hosting platform.
10. Deploy the applications.
11. Test production workflows.

### Completion Criteria

Game Hub runs in a production environment.

---

# 10. Development Rules

These rules apply to every phase.

## Rule 1 — Small Implementation Steps

Do not implement a complete feature in one large operation.

Break it into smaller tasks.

Example:

```text
Product Model
     |
     v
Test Model
     |
     v
Product Repository
     |
     v
Test Repository
     |
     v
Product Service
     |
     v
Test Service
     |
     v
Product Router
     |
     v
Test API
```

## Rule 2 — Backend First

For each feature:

```text
Backend
   |
   v
Backend Testing
   |
   v
Frontend
   |
   v
Frontend Testing
   |
   v
Integration
```

## Rule 3 — Understand Before Moving Forward

Do not move to the next task only because the code works.

Understand:

- What the code does.
- Why the code exists.
- How the components communicate.
- What can fail.
- How to test it.

## Rule 4 — Keep Modules Independent

Keep feature-specific code inside its feature module.

Avoid large files with unrelated responsibilities.

## Rule 5 — Avoid Unnecessary Abstractions

Do not create complex architecture for a feature that does not exist.

Start with a simple solution.

Improve it when the requirements grow.

## Rule 6 — Test Every Important Feature

Each feature must have suitable tests.

Do not wait until the end of the project to test the application.

## Rule 7 — Use AI Carefully

AI can help with:

- Code generation.
- Debugging.
- Refactoring.
- Documentation.
- Test creation.
- UI implementation.
- Learning new concepts.

However, AI-generated code must be reviewed.

Do not accept code without understanding its purpose.

## Rule 8 — Keep Documentation Updated

Each major phase must have:

- Requirements.
- Implementation notes.
- Testing results.
- Known issues.
- Completion status.

---

# 11. Technologies We Will Not Use at the Start

We will avoid unnecessary complexity.

We will not start with:

```text
Microservices
Kubernetes
Redis
Message Queues
GraphQL
Event-Driven Architecture
Complex Caching
Recommendation Systems
Advanced Analytics
Complex CI/CD
```

These technologies may become useful later.

We will introduce them only when the project has a clear requirement.

---

# 12. Project Completion Criteria

Game Hub will be successful when:

1. Customers can browse products.
2. Customers can search and filter products.
3. Customers can create accounts.
4. Customers can log in securely.
5. Customers can manage shopping carts.
6. Customers can complete checkout.
7. Customers can make verified payments.
8. Customers can receive digital products.
9. Customers can view their orders.
10. Administrators can manage products.
11. Administrators can manage orders.
12. Administrators can manage digital deliveries.
13. The application works on mobile and desktop.
14. Important workflows have automated tests.
15. The application can run in a production environment.

---

# 13. Learning Objectives

This project will teach the following skills.

## Backend

- FastAPI architecture.
- SQLAlchemy.
- PostgreSQL.
- Alembic.
- REST APIs.
- Authentication.
- Authorization.
- Database transactions.
- Payment integration.
- API testing.
- Security.

## Frontend

- HTML fundamentals.
- CSS fundamentals.
- JavaScript fundamentals.
- TypeScript.
- React.
- Next.js.
- App Router.
- Server Components.
- Client Components.
- React hooks.
- Component architecture.
- Tailwind CSS.
- UI component libraries.
- API integration.
- State management.
- Form validation.
- Responsive design.
- Frontend testing.

## Full-Stack Development

- HTTP communication.
- API contracts.
- Authentication flow.
- Error handling.
- Database integration.
- Frontend-backend integration.
- Application security.
- Docker.
- Deployment.
- Production debugging.

---

# 14. Final Architecture

At the end of the main development stages, the system will look like this:

```text
                         GAME HUB
                            |
              +-------------+-------------+
              |                           |
              v                           v
           FRONTEND                    BACKEND
              |                           |
           Next.js                     FastAPI
              |                           |
           React UI                 Modular Monolith
              |                           |
          TypeScript               +-------+-------+
              |                    |       |       |
          Tailwind               Users  Products Orders
              |                    |       |       |
          shadcn/ui               Auth    Cart  Payments
              |                    |       |       |
         TanStack Query            +-------+-------+
              |                            |
           Zustand                         |
              |                            v
              +------ REST API ------ PostgreSQL
                                           |
                                           v
                                      Digital Delivery
```

The frontend and backend will remain separate applications.

The backend will own business rules and persistent data.

The frontend will own the user interface and user experience.

Each feature will have a clear responsibility.

---

# 15. Final Development Philosophy

Game Hub is a learning and development project.

We will not try to build a large application in one step.

We will start with a small working application.

Then we will add features one at a time.

We will test each feature before we continue.

We will use modern technology, but we will avoid technology that does not solve a current problem.

**The main objective is not only to build Game Hub.**

**The objective is to understand how to design, develop, test, integrate and deploy a modern full-stack application.**
