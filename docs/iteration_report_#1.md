# Iteration Report #1

# What each person was responsible for accomplishing
  ## Noble
    - 'Connect routes to templates and scaffold event data structure'
  ## Lorenz
    - 'Set up Flask app and initialize project structure'
  ## Kevin
    - 'Create base HTML templates with layout inheritance'
  ## Rokin
    - 'Add events list section and placeholder filter UI to main page'

# What was completed
  ## Noble
  - ### Completed
    - 'Connect routes to templates and draft event adding structure' 
  - ### Not finished
    - ___
  - ### Issues
    - Renaming lines 
  ## Lorenz
  - ### Completed
  - 'Set up flask app and initialize project structure'
  - 'Add HTML templates and layout'
  - Pylint automated testing, bug fixes
    - ___
  - ### Not finished
    - ___
  - ### Issues
    - ___ 
      - ___

    ## Kevin
    - ### Completed
      - Add filter UI to main page
      - Add HTML layout templates
    - ### Not finished
      - ___
    - ### Issues
      -___
      -___

  ## Rokin

### Completed
  - Created and structured core HTML templates, ensuring compatibility with layout inheritance   
  - Fixed multiple rendering and data-passing bugs between backend and templates  
  - Verified partial user flows:login, add entry etc.
  - Reviewed templates to ensure correct variables are passed and displayed  
  - Identified mismatches between schema, routes, and templates  
  - Began preparing integration testing by mapping dependencies across user flows  

### Not finished
- Functional category filtering (UI exists but backend logic not fully connected)  
  - Full integration testing of user flow (blocked by incomplete login and RSVP systems)  
  - RSVP feature implementation (dependent on login/session system)  
  - Event detail page (not yet implemented)  

### Issues
- Login flow incomplete and not properly redirecting authenticated users  
  - Account creation and login handling inconsistent (mix of GET and POST across templates and backend)  
  - Backend schema and frontend templates not fully aligned  
    - Add-event form fields do not fully match database structure  
  - RSVP and event detail features not implemented, blocking end-to-end testing  
  - Some routes/pages remain placeholders (e.g., profile page)  
  - Template inconsistencies (`aside` vs `body` blocks)  
  - Navigation structure limited and not fully connected  
  - Merge conflicts caused previously fixed issues to reappear  
  - Concurrent edits on shared files led to inconsistencies  


# What was planned but *not* finished
  - Tabs
    - Tabs replaced with *hyperlinks* which are horizontally arranged, not verically arranged.
    - No CSS used to make tabs pretty

# What troubles or issues we encountered
  - Pylint testing
    - User login had redundant, unused names
    - Some routes led to nowhere or were redundant
  - Fixing merge issue (Merge was too big to merge)
  - Documentation issues (login.html)
  - Working on the same area at the same time
    - Job assignment
  - Py 

# What adjustments to overall design were discovered
  - Adding more categories to events
  - RSVP
    - Login database mechanism wasn't properly completed; this is a prerequisite
    for completing the RSVP.


# One tool or process which was especially helpful and why.
  - Pylint automated testing
    - Helped expose naming inconsistencies, created the new standard for database table 
    names
  - Group Chat Merge Resolution
    - Able to discuss what to include together, giving all project members a clearer sense of where we
    were going groupwise.

# Plan for the coming iterations
  - Implement Login with Login Database
  - Create profile tab with ability to select interests, RSVP events
    - Add preferences section to profile 
  - Improve overall aesthetic (CSS)
  - Make category filter option functional
  - Create one-click RSVP button on each event slide 
  - Integration testing; improving automated tests to check work as it is made
  - Improve Add-events page, making it fully functional
    - Add event button
  - RSO Manager tab
    - Edit login database to keep track of who is RSO manager
    - Implement RSO tab only for verified RSO accounts
  - Build RSO management dashboard with RSVP count
    - RSO tab
  - Encrypt Database passwords
  - Password entry should be blurred


## Which user stories we plan to complete in the coming iteration
  - We plan to complete user stories 5-12

## Who will be responsible for which user stories in the coming iteration.
  ### Noble
  - As a student, when I click on an event, I want to view detailed information for that event, including time, location, and description, so that I can decide whether the event fits my schedule and interests. 
  - As an RSO manager, I want to create and publish events with relevant details such as title, time, location, and category, so that students can find and attend our events.
  - As an RSO manager, I want to edit the text present on our live event pages using the RSO tab, so that last minute changes can be made and notified to the RSVPd students
  - As an RSO manager, I want to see a live RSVP count for my event so that I can prepare the right amount of food, chair, materials... etc
  ### Lorenz
  - As a student, I'd want to filter events by category such as academic, cultural, social, etc. so that I can quickly find events that match my preferences.
  - As a student, I'd want a ‘preferences’ section, where I can enter my preferences so that my events recommendations align with my interests.
  ### Rokin
  - As a student, I want to be able to RSVP to an event with one click so that I can confirm my attendance and receive notifications.
  - As a student, I want to view a list of events I've RSVPed to on my profile so that I can keep track of my upcoming commitments.
  ### Kevin
  - (CSS)

#### Afterthought
  - Password Encryption
    - Rokin
  - Edit Database Schema
    - Lorenz
  - Add RSO account creation
    - Lorenz
  - Integration Testing
    - Rokin