## *A Note.*
    With regards to unit testing, we use the [Arrange, Act, Assert (AAA)](https://www.tftus.com/blog/what-is-unit-testing-in-software-testing) paradigm. Each user story has three test steps, and these correspond to the steps
of the AAA paradign in that order.

    User stories that are deemed the most central to the experience of the most users (such as adding the main page) receive higher priority; niche uses and
features that represent a small number of users have the least priority. Also, user stories which are both difficult to construct and are not central to the
design concept would receive a low priority. On the other hand, simple user stories which reference the design concept will receive high priority.

    Estimates detail the predicted time of completion and the number of people expected to work on the assignment in question.
    

# Finished User Stories 
-----------------------

As a student, I'd want to create a new account or login to my account so that my information can be saved.

  - Priority: 1 
  - Estimate: 2 days | 1 person 
  - Confirmation:

    1. Arrange - Create the app.py. Create a function 'def login()'. Create 'print('In def login())'.
    2. Act - Run 'flask run' in the CLI.
    3. Assert - If the CLI reads 'In def login()', then return true. Otherwise, return false.

As a student, I'd want to view a list of all upcoming campus events in one place, so that I can easily stay informed about what is happening around campus without checking multiple sources.

  - Priority: 1 
  - Estimate: 2 days | 1 person 
  - Confirmation:

    1. Arrange - Create the function 'def main()'. Create 'print(f"Is there an events database? {entries==True}")'.
    2. Act - Run 'flask run' in CLI.
    3. Assert - If the CLI response reads 'Is there an events database? True', test returns true. Else returns false.

As a student, I'd want to filter events by category such as academic, cultural, social, etc. so that I can quickly find events that match my preferences.

  - Priority: 1 
  - Estimate: 2 days | 1 person
  - Confirmation:

    1. Arrange - Create index file 'main.html'. Create layout. Create form. (filter button)
    2. Act - Run 'flask run' in CLI. Press filter button on main page.
    3. Assert - If the filter button is a dropdown with selectable items, then test returns true. Otherwise, test return false.

As a student, I'd want a ‘preferences’ section, where I can enter my preferences so that my events recommendations align with my interests.

  - Priority: 2 
  - Estimate: 1 day | 1 person
  - Confirmation:

    1. Arrange - Create index file 'main.html'. Create layout. Create form. (preferences tab)
    2. Act - Run 'flask run' in CLI. Press preferences button on main page.
    3. Assert - If the button brings us to a page that extends the main page, then test returns true. Otherwise, test returns flase.

As a student, when I click on an event, I want to view detailed information for that event, including time, location, and description, so that I can decide whether the event fits my schedule and interests.

  - Priority: 2  
  - Estimate: 1 day | 1 person
  - Confirmation:
    
    1. Arrange - Create index file 'main.html'. Create layout.
    2. Act - Run 'flask run' in CLI. Click an event in the main page feed. 
    3. Assert - If a page is loaded, without reloading the page, and this page shows us desired info, then test returns true. Otherwise, returns false.

As a student, I want to be able to RSVP to an event with one click so that I can confirm my attendance and receive notifications.

  - Priority: 2  
  - Estimate: 1 day | 1 person
  - Confirmation:

    1. Arrange - Create index file 'main.html'. Create layout. Create a form.
    2. Act -. Run 'flask run' in CLI. Click the form.
    3. Assert - If the form is a button, and upon clicking the button indicated the RSVP sent, then test returns true. Otherwise, returns false.

As a student, I want to view a list of events I've RSVPed to on my profile so that I can keep track of my upcoming commitments.

  - Priority: 3 
  - Estimate: 6 hours | 2 people
  - Confirmation:

    1. Arrange - Create index file 'profile.html'. Extend layout. Create form in 'main.html' with label 'preferences'.
    2. Act - Run 'flask run' in CLI. Click preferences tab.
    3. Assert - If the form in 'main.html' loads a page with a list of preferences, then test returns true. Otherwise, returns false.

As an RSO manager, I want to create and publish events with relevant details such as title, time, location, and category, so that students can find and attend our events.

  - Priority: 3 
  - Estimate: 6 hours | 2 people
  - Confirmation:

    1. Arrange - Create index file 'management.html'. Create form in 'main.html' with label 'management'.
    2. Act - Run 'flask run' in CLI. Click management form.
    3. Assert - If the form is a button and loads a page with management options upon click, then test returns true. Otherwise, returns false.

As an RSO manager, I want to edit the text present on our live event pages using the RSO tab, so that last minute changes can be made and notified to the RSVPd students

  - Priority: 3 
  - Estimate: 6 hours | 2 people
  - Confirmation:

    1. Arrange - Create index file 'management.html'. Create Jinja for-loop in this file. Create 'console.log(entries)'. Create function 'def management()'.
    2. Act - Run 'flask run' in CLI. Go to browser and click 'inspect' and then 'console'. Then go to main page and click 'management'.
    3. Assert - If the browser returns the contents of an array for 'console.log(entries)' and loads a new page upon clicking 'management', test returns true.
            Otherwise, it returns false.

As an RSO manager, I want to see a live RSVP count for my event so that I can prepare the right amount of food, chair, materials... etc

  - Priority: 4 
  - Estimate: 1 hour | 2 people
  - Confirmation:


    1. Arrange - Create index file 'management.html'. Create function 'def management()'.
    2. Act - Run 'flask run' in CLI. Go to main page and click 'management'.
    3. Assert - If a box with an RSVP count can be seen in the browser window, then return true. Otherwise, return false.

As a university faculty, I want to filter events according to whether they conform to campus policy to remove events for that reason.

  - Priority: 4 
  - Estimate: 1 hour | 2 people
  - Confirmation:

    1. Arrange - Create index file 'faculty.html'. Create function 'def faculty()'.
    2. Act - Run 'flask run' in CLI. Go to main page and click 'faculty'. Click the form labeled 'filter'.
    3. Assert - If there exists a form named 'filter' on the browser window and this form is a dropdown with form-like options for filter, then this
            test returns true. Otherwise, return false.

As an RSO manager, I want to filter my main-page feed so that I can more easily control the events I'm involved in.

  - Priority: 4 
  - Estimate: 1 hour | 2 people
  - Confirmation:

    1. Arrange - Create index file 'management.html'. Create function 'def management()'.
    2. Act - Run 'flask run' in CLI. Go to main page and click 'management'. Click the form labeled 'filter'.
    3. Assert - If there exists a form named 'filter' on the browser window and this form is a dropdown with form-like options for filter, then this
            test returns true. Otherwise, return false.

As a student, I want send messages to friends so I can send important information about events to them.
 
  - Priority: 4 
  - Estimate: 2 days | 2 people
  - Confirmation:

    1. Arrange - Create file 'friends.html'. Create function 'def friends()'. In the index file, create a form labelled 'friends'.
    2. Act - Run 'flask run' in CLI. Go to main page and click 'friends'. Click the form labeled 'filter'.
    3. Assert - If there exists a form at the bottom of the browser window which accepts text, and upon submission of this form a slide is added
        to the aside above with the text, then this test returns true. Otherwise, returns false.
 
As a faculty member, I want to label events in such a way that university students can't change them so that I have control over filter results

  - Priority: 4 
  - Estimate: 3 days | 2 people
  - Confirmation:

    1. Arrange - Create index file 'faculty.html'. Create function 'def faculty()'. Create file 'faculty_preferences.html'. Create a form with
        label 'Faculty Preferences'. Within 'def faculty', create 'db = get_db()'.
    2. Act - Run 'flask run' in CLI. Go to main page and click 'faculty'. Click the form that reads 'Faculty preferences'. 
    3. Assert - If there exists a form named 'faculty preferences' on the browser window, this form is a dropdown with form-like options,
        this form contains a list of preferences, and submission of this form triggers a SQL query, then this test returns true. Otherwise, return false.


### References
--------------

This file used AI (specifically, Google Search AI) to fetch answers. Here is a citation:

###### Citation 1

Company Name: Google (2026)
Prompt Used: 

  - "What is an 'test step' with respect to unit testing"

Response:

  - "In unit testing, a "test step" is an individual action or instruction within a test case that contributes to verifying a specific behavior or outcome
  -  of a small, isolated unit of code ... Test steps are a core component of a well-structured test case and generally follow the "Arrange -, Act -, Assert -" pattern...".

Websites Cited in AI Response (which were used here):

[https://www.tftus.com/blog/what-is-unit-testing-in-software-testing]

###### Citation 2

Company Name: Google (2026)
Prompt Used:

  - "What is an 'estimate' with respect to unit testing"

Response:

  - "An estimate with respect to unit testing is a prediction of the time, effort, and resources required to write, maintain, and execute unit tests for a
  - given piece of software code. It is an educated guess aimed at helping teams balance code quality with project deadlines, often including the creation of
  - test scenarios, setup of test environments, and debugging."

Websites Cited in AI Response (which were used here):

###### Citation 3

Company Name: Google (2026)
Prompt Used:

  - "How do I cite AI?"

Response:

  - "Citing AI-generated content (like ChatGPT or Gemini) requires identifying the AI tool as the author, the company as the publisher, and the prompt used,
  - along with the date of generation. APA Style uses the format: Company Name. (Year). Title of Chat [Type of model/tool]. URL."

Websites Cited in AI Response (which were used here):
