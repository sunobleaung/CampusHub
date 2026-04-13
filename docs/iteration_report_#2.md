# Iteration Report #2

# What each person was responsible for accomplishing
  ## Noble
* Events details page and add events button
* Make it so that only RSO accounts can add events

  ## Lorenz
  - Complete profile page, including the ability to add preferences
  - Encrypt and decrypt passwords
  - Integration testing for profile page, ability to rsvp, and the differences in priveledge 
  - for rso and student accounts
  ## Kevin
  - Complete overall styling for all web pages.
  - Fix filter UI bug for Add-Culture filter.

  ## Rokin


# What was completed
  ## Noble
  - ### Completed
    - Completed event details page and add events button
    - Helped with some css for add events button
    - Made it so that only RSOs can add event
  - ### Not finished
    - Still helping with css
    - Will help with integration testing
    - Accessability
  - ### Issues
    - Merge conflicts kept messing with events detail and add button but has been fixed
  ## Lorenz
  - ### Completed
    - Completed profile page rendering and ability to add preferences to database
    - Integration testing for login, entering profile page
    - Minor CSS and HTML changes
  - ### Not finished
    - ___
  - ### Issues
    - ___ 

  ## Rokin

### Completed
- Implemented core RSVP functionality:
  - Linked users to events in the database
  - Created RSVP route with duplicate prevention
  - Added RSVP button to both main page and event detail page
  - Displayed RSVP state (already RSVPed vs button)
- Added RSVP-related testing
- Fixed multiple failing tests (test_messages, test_profile)
- Aligned schema, backend, and templates after RSVP integration
- Fixed rendering issues (especially description + HTML handling)
- Passed correct data between routes and templates (events, RSVP state, etc.)
- Continued reviewing templates to ensure expected variables are correctly used
- Helped stabilize the app after merge/refactor issues

### Not finished
- Un-RSVP functionality (still working on removing RSVP)
- Profile page fully reflecting RSVP data cleanly
- Some testing issues still being figured out
- Full end-to-end integration testing

### Issues
- Testing breaking due to schema and field mismatches
- Login/session flow still not fully reliable, affecting RSVP behavior
- Some inconsistencies between routes, templates, and database structure
- Debugging took longer due to earlier merge conflicts and refactoring
- Integration testing partially blocked by incomplete flows

### In progress / next steps
- Working on Un-RSVP button and logic
- Fix remaining test issues and edge cases
- Do full integration testing across all flows (login - event - RSVP - profile)
- Clean up remaining inconsistencies between frontend and backend

Expected to finish remaining parts by 4/10 night
  - ___ 

  ## Kevin
  - ### Completed
    - Improved styling for login, create account, and main events page (including event list and navigation bar)
    - Implemented backend-connected category filter so events update based on selected category
  - ### Not finished
    - Styling for profile page, add logo and work on styling issues caused by merge conflict.
  - ### Issues
    - Filter UI not working for Add-Culture
    - Styling difference after merge conflict.

# What was planned but *not* finished
  - Cannot filter based on preferences
  - Integration tests fail not because program doesn't work necessarily but because
    - integration tests are not complete.
  - CSS looks bad. 

# What troubles or issues we encountered
  - Cannot easily transfer database data between functions in integration testing
  - Slow to figure out a good way to run the tests in an understandable way
  - Session does not always have required data; caused 404 errors and many others
  - Database is not initialized in the program 
  -     

# What adjustments to overall design were discovered
  - 

# One tool or process which was especially helpful and why.
  - This website: [flask testing](https://flask.palletsprojects.com/en/stable/testing/)
    - It was used to understand clients as an object better.
  - 

# Plan for the coming iterations
  - Last iteration

## Which user stories we plan to complete in the coming iteration
  - Last iteration

## Who will be responsible for which user stories in the coming iteration.
  ### Noble
  - Last iterations and stories. Finals
  ### Lorenz
  - Last Iteration
  ### Rokin
  - Mentioned above. We're in the final process, so not working on new features.
  ### Kevin
  - Filter UI and CSS styling across all pages.

## One important thing each of us learned in the iteration.
  ### Noble
- Learned how to make it so accounts have selective access to parts of the app.
  ### Lorenz
- Learned how to pass databases between tests
  ### Rokin
-
  ### Kevin
-