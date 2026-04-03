*This was created by merging iteration plans 3 and 2*

# Iteration Plan 2 – Campus Hub

## Team: Campus Hub Team

## Iteration Dates:
April 5 – April 18, 2026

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

Complete Priority 2 features and implement Priority 3 features, with selected Priority 4 work if time permits.

---

## User Stories Included

### Priority 1
- Create a new account or login
- View a list of all upcoming campus events
- Filter events by category

### Priority 2
- View detailed event information
- RSVP to an event

### Priority 2
- Preferences section
- RSVP functionality completion

### Priority 3
- View RSVPed events on profile
- Create and publish events as an RSO manager
- Edit live event pages as an RSO manager

### Priority 4
- Live RSVP count for RSO managers, if time permits

---

## Planned Tasks

### 1. Backend: Database and Authentication (Lorenz)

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

### 3. Frontend: Event Display and Detail Page (Su Noble Aung)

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

## Key Metrics

- Total Estimated Hours: ~64–80 hours
- Total Tasks Planned:8 

---

## Assumptions

- Iteration 1 structure is completed and stable
- Database setup will support current user stories
- Priority 1 and earlier Priority 2 work is complete
- Existing routes and templates can be expanded without major redesign

---

## Risks

- Database connection issues
- Authentication bugs
- Template-data mismatch
- RSVP data inconsistencies
- Bugs in event editing
- Time constraints for Priority 4 features

---

## Success Criteria

- Users can log in
- Events are stored and displayed dynamically
- Filtering works
- Event detail page works
- Basic RSVP works
- Users can view RSVPed events on profile
- RSO managers can create and edit events
- Preferences section is accessible
- RSVP count is visible if completed