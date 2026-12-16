# The Sugar Jar — Sweet Tasting & Party Box Booking Portal

**The Sugar Jar** is a full-stack Django web application that allows customers to browse artisan sweet tasting packages and book a tasting lounge slot or custom party box collection online. Users can register an account, create bookings with automatic double-booking prevention, and view, edit, or cancel their reservations.

---

## User Experience (UX) — The 5 Planes

### 1. Strategy Plane
* **Site Owner Goal:** Provide a reliable online booking system for sweet tasting sessions and custom party box collections without manual double-bookings.
* **Customer Goal:** Browse available sweet packages, create an account, book a preferred date and time slot, and easily view, edit, or cancel existing bookings.

### 2. Scope Plane (User Stories)
* **US01 — View Packages:** As a visitor, I want to see the available sweet tasting and party box packages with prices and guest sizes so I can choose what to book.
* **US02 — Register & Log In:** As a customer, I want to create an account and log in securely so my bookings are linked to me.
* **US03 — Create a Booking:** As a logged-in user, I want to book a package for a chosen date, time slot, and number of guests.
* **US04 — Double-Booking Protection:** As a customer and site owner, I want the site to prevent two bookings for the exact same date and time slot so slots never clash.
* **US05 — View, Edit & Cancel Bookings (CRUD):** As a logged-in user, I want to view my upcoming bookings, update details if my plans change, or cancel a booking with a confirmation prompt.

### 3. Structure Plane (Navigation & Relational Database)
* **Navigation Menu:** Consistent Bootstrap 5 navbar with links to **Home**, **Book a Slot**, **My Bookings**, and **Register / Login / Logout** based on whether the user is logged in.
* **Database Entities:**
  * `User` (Django built-in authentication model) — One-to-Many relationship with `Booking`.
  * `SweetPackage` (`name`, `description`, `price`, `serves_guests`, `dietary_info`) — One-to-Many relationship with `Booking`.
  * `Booking` (`user` ForeignKey, `package` ForeignKey, `booking_date`, `time_slot`, `guests`, `special_notes`, `created_on`).

### 4. Skeleton Plane (Wireframes)
Low-fidelity wireframes were sketched across **Mobile (375px)**, **Tablet (768px)**, and **Desktop (1440px)** screen sizes before building the templates:
* `docs/wireframes/home-wireframes.png` — Hero welcome banner, responsive package cards (3 columns on desktop, 2 on tablet, 1 on mobile), and booking button.
* `docs/wireframes/bookings-wireframes.png` — Booking form layout and "My Bookings" card list with **Edit** and **Cancel** buttons.

### 5. Surface Plane
* **Colours:** Soft cream background (`#FFFDF9`), berry pink primary buttons (`#C2185B`), deep plum header/footer (`#2D142C`), and dark charcoal text (`#222222`) for strong readability.
* **Fonts:** `Poppins` for headings and `Open Sans` for body text via Google Fonts.
