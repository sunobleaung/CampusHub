# Iteration Plan 2 – Campus Hub

## Team: Campus Hub Team

## Iteration Dates:
April 5 – April 11, 2026

## Plan Date:
April 4, 2026

---

## Team Members

- Su Noble Aung – Backend (Python, Database)
- Lorenz Hunter – Frontend (Flask, Jinja, UI)
- Rokin Prottoy – Documentation, Testing, Integration Support
- Kevin Chacko – Database, Testing

---

## Iteration Goal

Complete Priority 1 user stories with working functionality and begin Priority 2 features.

---

## User Stories Included

### Priority 1
- Create a new account or login
- View a list of all upcoming campus events
- Filter events by category

### Priority 2
- View detailed event information
- RSVP to an event

---

## Planned Tasks

### 1. Backend: Database and Authentication (Su Noble Aung)

- Create initial database schema for users and events
- Connect database to Flask app
- Implement basic login functionality

Estimated: 10–12 hours

---

### 2. Backend: Event Data and RSVP Logic (Kevin)

- Implement event storage and retrieval
- Add basic RSVP logic
- Support category-based filtering

Estimated: 8–10 hours

---

### 3. Frontend: Event Display and Detail Page (Lorenz)

- Make event list display dynamically
- Make filter dropdown functional
- Create event detail page

Estimated: 8–10 hours

---

### 4. Integration, Testing, and Documentation (Rokin)

- Connect backend data to templates
- Test login, filtering, and event detail navigation
- Update docs as needed

Estimated: 6–8 hours

---

### 5. Backend: Profile and Event Management (Su Noble Aung)

- Add profile route for RSVPed events
- Implement event creation
- Implement event editing

Estimated: 10–12 hours

---

### 6. Backend: RSVP Tracking and Count (Kevin)

- Link users and events through RSVP data
- Add RSVP count logic for management view

Estimated: 8–10 hours

---

### 7. Frontend: Profile and Management Pages (Lorenz)

- Create `profile.html`
- Create `management.html`
- Add forms/UI for event creation and editing
- Display RSVP count in management page

Estimated: 8–10 hours

---

### 8. Integration, Testing, and Documentation (Rokin)

- Connect profile and management pages to backend
- Test RSVP list, event creation, and editing
- Update documentation and record issues

Estimated: 6–8 hours

---
---

## Key Metrics

- Total Estimated Hours: ~32–40 hours
- Total Tasks Planned: 4

---

## Assumptions

- Iteration 1 structure is completed and stable
- Database setup will support current user stories

---

## Risks

- Database connection issues
- Authentication bugs
- Template-data mismatch

---

## Success Criteria

- Users can log in
- Events are stored and displayed dynamically
- Filtering works
- Event detail page works
- Basic RSVP works