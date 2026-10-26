# StudentHub Portal - Web Development Frameworks (ITUE203)

**Institution:** Charotar University of Science and Technology (CHARUSAT)  
**Faculty:** Faculty of Technology & Engineering (FTE)  
**Department:** Information Technology (IT)  
**Semester:** 3rd Semester (Odd 2026-27)  

---

## 📌 Project Overview & Practical Coverage (Practicals 1 to 5)

StudentHub is a responsive, accessible, and interactive student web portal designed to unify university courses, timetables, assignments, campus events, and student communication.

| Practical No. | Title | Core Technology & Deliverables |
| :--- | :--- | :--- |
| **Practical 1** | Project Initiation, Requirement Analysis, Sitemap & Setup | Problem definition, sitemap, navigation flow, folder structuring, README |
| **Practical 2** | Semantic HTML5 Pages with Accessibility Structure | 10+ semantic HTML5 pages (`<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`), ARIA attributes, skip-to-content links |
| **Practical 3** | Responsive UI Design with CSS Grid & Flexbox | CSS3 custom properties, CSS Grid, Flexbox layouts, mobile-first responsive media queries |
| **Practical 4** | JavaScript DOM Manipulation & UI Interactivity | Dark/Light theme switcher (localStorage), hamburger menu, FAQ accordion, event modal popup, carousel slider, notification banner |
| **Practical 5** | Registration Form with Frontend Validation | Real-time regex validation for Name, Email, Mobile, Password strength meter, Confirm Password match, Course, Year, Terms |

---

## 🗺️ Sitemap & Page Navigation Flow (Practical 1 & 2)

```
StudentHub Portal
├── Home (HomePage.html)
│   ├── Hero Banner & Quick Access Grid
│   ├── Latest Announcements Slider (Practical 4)
│   ├── Featured Events Grid with Modal Popup (Practical 4)
│   └── Top Notification Banner (Practical 4)
├── About Us (AboutUs.html)
│   ├── Mission & What We Offer
│   └── Core Values (Learn, Connect, Grow)
├── Campus Events (Events.html)
│   ├── Category Filter (Seminars, Hackathons, Workshops)
│   └── Event Details Modal Popup (Practical 4)
├── Student Registration (register.html)
│   └── Practical 5 Validated Registration Form & Password Strength Meter
├── Student Login (LoginPage.html)
│   └── Login Form with Remember Me & Forgot Password Modal
├── Student Dashboard (dashboard.html)
│   ├── Academic Stats (Attendance, Courses, Assignments)
│   ├── Live Class Timetable
│   └── Department Notice Board
├── Frequently Asked Questions (FAQ.html)
│   ├── Live Search Filter
│   └── Collapsible Accordion (Practical 4)
├── Student Feedback (Feedback.html)
│   ├── Interactive Star Rating
│   └── Validated Feedback Submission
├── Student Profile (profile.html)
│   └── Academic Credentials, CGPA & Profile Overview
├── Admin Panel (Admin.html)
│   └── Registered Student Records & System Overview
└── Contact Us (ContactUs.html)
    └── Campus Information & Query Form
```

---

## 📁 Project Directory Structure

```
Student Hub/
├── style.css             # Unified Responsive CSS3 Design System (Grid, Flexbox, Themes)
├── main.js               # Practical 4 Interactivity (Theme toggle, Slider, Modal, Nav)
├── validation.js         # Practical 5 Form Validation & Strength Meter Logic
├── faq.js                # Practical 4 Accordion Toggle & Search Filter Logic
├── HomePage.html         # Portal Landing Page
├── AboutUs.html          # About StudentHub Page
├── register.html         # Validated Student Registration Page (Practical 5)
├── LoginPage.html        # Student Authentication Page
├── dashboard.html        # Academic Dashboard Page
├── Events.html           # Campus Events & Workshops Page
├── FAQ.html              # Collapsible FAQ Page (Practical 4)
├── Feedback.html         # Interactive Feedback Page
├── ContactUs.html        # Contact & Query Page
├── profile.html          # Student Academic Profile Page
├── Admin.html            # Admin Overview Portal
├── README.md             # Project Documentation & Practical Guide
├── Logo(5).png           # University / Portal Logo Asset
└── Homeimage.png         # Hero Illustration Asset
```

---

## 🧪 Validation & Features Checklist

- [x] **Semantic HTML5:** `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>` across all pages.
- [x] **Responsive Layouts:** Mobile-first design using standard CSS Grid and Flexbox with zero hardcoded margin hacks.
- [x] **Theme Persistence:** Dark / Light theme switch remembered via `localStorage`.
- [x] **Collapsible Accordion:** Expand / collapse with keyboard navigation on `FAQ.html`.
- [x] **Image/Content Slider:** Auto-sliding & manual controls on `HomePage.html`.
- [x] **Modal Popups:** Dynamic quick-view modals on `HomePage.html`, `Events.html`, `register.html`, and `LoginPage.html`.
- [x] **Form Regex Validation:**
  - Name: `^[a-zA-Z\s]{3,50}$`
  - Student ID: `^[a-zA-Z0-9]{3,15}$`
  - Email: Standard RFC email regex format
  - Mobile: `^[6-9]\d{9}$` (10-digit)
  - Password: Min 8 chars, uppercase, lowercase, number, special symbol
  - Live visual feedback & real-time strength meter.
