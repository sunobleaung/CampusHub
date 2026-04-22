# Iteration Report #3

# What each person was responsible for accomplishing
  ## Noble
  - RSO management dashboard

  ## Lorenz
  - Ability to change profile image
  - Preference Button dynamics
  - 
  ## Kevin
  - The frontend of the application, specifically the profile page, was improved.
  - The profile page was updated to use the shared layout template so that it matches the rest of the website, including the navbar and overall styling.
  - The interest selection feature was implemented by adding toggle functionality, allowing preferences to be added and removed. 
  - Selected preferences were also visually highlighted so that user choices can be clearly seen.
  - Additionally, the design of the profile page was improved by organizing it into sections such as profile information, interests, and saved events, and styling was updated to ensure consistency with the main events page.

  ## Rokin
  - Worked on fixing issues from the issue list and improving overall consistency
  - See below for details.

# What was completed
  ## Noble
  - ### Completed
  - RSO management dashboard
  - Fix account creation flow
  - Database no longer re-initialized on every login.
  - Authentication at login.
  - ### Not finished
  - ### Issues
  ## Lorenz
  - ### Completed
  - Add ability to change profile image
  - Add preference button hover features. 
  - Navbar for /profile is at the top now.
  - Maybe 5 lines of integration testing
  - ### Not finished
  - Filter cannot filter by preference
  - Did not add date, time to profile events.
  - ### Issues
    - ___ 

  ## Rokin

- ### Completed
  - Worked on fixing issues from the issue list and improving overall consistency
  - Added backend validation:
    - Prevent events from being created in the past
    - Limit description length
  - Fixed duplicate preferences issue (prevent same preference being added multiple times)
  - Removed unsafe `|safe` usage across templates to fix XSS vulnerability
  - Fixed integration issues between schema, backend queries, and templates (especially image field mismatches)
  - Updated queries to include required fields (e.g., image) to prevent runtime/template errors
  - Fixed failing tests:
    - Updated test data to use future dates (to pass validation)
    - Updated test expectations for escaped HTML output
    - Resolved schema-related test errors
  - Cleaned up inconsistencies across templates and routes to improve stability

- ### Not finished
  - Implement customizable event images
  - Implement customizable profile images

- ### Issues
  - Tests were failing due to new validations (past date restriction) conflicting with old test data
  - HTML escaping changes broke existing test expectations
  - Schema and template mismatches caused runtime errors (e.g., missing image field)



### In progress / next steps
-
  - ___ 

  ## Kevin
  - ### Completed
    - Updated the profile page to use the shared layout template for consistent navbar and styling 
    - Implemented toggle functionality for interest preferences (add/remove)
    - Added visual highlighting for selected preferences 
    - Improved profile page layout by organizing sections (profile info, interests, RSVP’d events)
    - Styled saved events to match the main events page design
  - ### Not finished
    - Almost done. Need to make sure the website looks uniform and is accessible.
  - ### Issues
    - Merge conflicts in profile page.

# What was planned but *not* finished
  - Filtering events based on user preferences was not completed 
  - Adding limits to event input fields  was not implemented completely 
  - Automatically deleting events after they have occurred was not implemented 
  - Uploading images for events and improving default event images was not completed 
  - Expanding the profile page to include more user information was not finished

# What troubles or issues we encountered
  - The navbar appeared at the bottom of the profile page due to not using the shared layout template initially 
  - Difficulty understanding how the interest button feature should behave and how to implement it correctly 
  - Issues with filtering events based on user preferences not working as expected 
  - Inconsistent spacing and layout problems in the profile page (especially interest buttons)
  - Minor bugs caused by incorrect HTML/Jinja placement (such as class vs name attributes)
  - Some features required backend logic changes which took additional time to debug

# What adjustments to overall design were discovered
  - Using a shared layout template for all pages is important for consistency (navbar, styling, structure)
  - The profile page design needed to match the main page in terms of colors, spacing, and layout 
  - Interest buttons were changed to a toggle system to improve user interaction 
  - Saved events were styled similarly to the main event cards for a consistent user experience 
  - UI needed to stay simple and clean rather than adding overly complex styling

# One tool or process which was especially helpful and why.
  - GitHub Issues were especially helpful because they allowed tasks and bugs to be clearly tracked and assigned 
  - Breaking work into small issues made it easier to focus on one feature at a time 
  - Debugging using Flask error messages and testing changes step-by-step helped identify problems quickly

# Plan for the coming iterations
  - Complete remaining backend features such as preference-based filtering 
  - Add input validation for event creation and editing (word limits, date restrictions)
  - Improve event management features (such as auto-deleting past events)
  - Continue improving UI consistency across all pages

## Which user stories we plan to complete in the coming iteration
  - As a student, I want events to be filtered based on my preferences so I can find relevant events easily 
  - As a user, I want validation on event inputs so that invalid data (like past dates) cannot be submitted 
  - As an organizer, I want to upload images for events so they are more visually appealing 
  - As a user, I want outdated events to be removed so the event list stays relevant

## Who will be responsible for which user stories in the coming iteration.
  ### Noble
  -
  ### Lorenz
  - Learned how to submit a form for images/non-textual data
  ### Rokin
  - Add restrictions for username and password (length/format validation)
  - Complete customizable event and profile image features
  - Continue thorough integration testing and fix remaining inconsistencies

  ### Kevin
  - I will be responsible for the overall CSS and will be taking on issues if i can.
