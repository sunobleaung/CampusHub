# Iteration Plan 3 – Campus Hub

## Team: Campus Hub Team

## Iteration Dates:
April 12 – April 18, 2026

## Plan Date:
April 11, 2026

---

## Team Members

- Su Noble Aung – Backend (Python, Database)
- Lorenz Hunter – Frontend (Flask, Jinja, UI)
- Rokin Prottoy – Documentation, Testing, Integration Support
- Kevin Chacko – Database, Testing

---

## Iteration Goal

Complete Priority 2 features and implement Priority 3 features, with selected Priority 4 work if time permits.

---

## User Stories Included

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

### 1. Backend: Profile and Event Management (Su Noble Aung)

- Add profile route for RSVPed events
- Implement event creation
- Implement event editing

Estimated: 10–12 hours

---

### 2. Backend: RSVP Tracking and Count (Kevin)

- Link users and events through RSVP data
- Add RSVP count logic for management view

Estimated: 8–10 hours

---

### 3. Frontend: Profile and Management Pages (Lorenz)

- Create `profile.html`
- Create `management.html`
- Add forms/UI for event creation and editing
- Display RSVP count in management page

Estimated: 8–10 hours

---

### 4. Integration, Testing, and Documentation (Rokin)

- Connect profile and management pages to backend
- Test RSVP list, event creation, and editing
- Update documentation and record issues

Estimated: 6–8 hours

---

## Key Metrics

- Total Estimated Hours: ~32–40 hours
- Total Tasks Planned: 4

---

## Assumptions

- Priority 1 and earlier Priority 2 work is complete
- Existing routes and templates can be expanded without major redesign

---

## Risks

- RSVP data inconsistencies
- Bugs in event editing
- Time constraints for Priority 4 features

---

## Success Criteria

- Users can view RSVPed events on profile
- RSO managers can create and edit events
- Preferences section is accessible
- RSVP count is visible if completed