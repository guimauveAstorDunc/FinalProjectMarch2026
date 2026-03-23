# Project Group Report - 1
## Team: `Team 14`
List team members and their GitHub usernames
* `Casey Cartagena`,	`caseyCarta`
* `Charlie McGill`,		`CDMcGill`
* `Jessica Signore`,	`jsignore123`
* `Kenerson Cronin`,	`kenerson-cronin`
---
**Instructor**: Sakire Arslan Ay
----
## 1. Iteration 1 - Summary
<h2>Students</h2>

1. As a [Student], I want to [Log In using my Email and Password].  **(Charlie McGill)**
1. As a [Student], I want to [Create a Student Account with my Profile Information].  **(Charlie McGill)**
1. As a [Student], I want to [View my Profile]. **(Kenerson Cronin, Jessica Signore, Casey Carta)**
1. As a [Student], I want to [Edit my Profile] so that [I can update my profile inzformation as needed]. **(Kenerson Cronin, Jessica Signore, Casey Carta)**
1. As a [Student], I want to [View Open PLA Positions] so that [I can discover all available PLA positions I might be interested in applying for, and get a quick preview of the most relevant details about the course].  **(Charlie McGill)**
1. As a [Student], I want to [Add a Past PLA Position] so that [Instructors can know each PLA position I've been in].**(Jessica Signore)**
<h2>Instructors</h2>

1. As an [Instructor], I want to [Activate my Preloaded Account] so that [I can log in]. **(Charlie McGill)**
1. As an [Instructor], I want to [Log In using my Email and Password].  **(Charlie McGill)**
1. As an [Instructor], I want to [View my Profile]. **(Casey Carta)**
1. As an [Instructor], I want to [Edit my Profile] so that [I can update my profile information as needed]. **(Casey Carta)**
1. As an [Instructor], I want to [Add a New Course Section] in order to [Establish the Available Sections that PLAs can Apply for]. **(Casey Carta)**
1. As an [Instructor], I want to [Create PLA Positions] so that [I can establish the number of PLAships needed, and so that Students can view the Details of the Course Section and the Corresponding Position, and Apply for them if they meet the requirements]. **(Kenerson Cronin)**

----
## 2. Iteration 1 - Sprint Retrospective
Overall things went well. One thing we could be better at is splitting tasks before we start working. We should have also made the user stories a bit earlier although it all worked out well. We also agree that we should communicate project deadlines a little bit better as they aren’t all in the same spot on canvas. We struggled a bit with merging but after a little practice we feel more comfortable. 

----
## 3. Product Backlog refinement

Simply, the changes made to the product backlog after iteration1 involved splitting user stories into the individual sub-issues, each of which describe the implementation of an individual component of the user story as “tasks.”

After reflecting upon the product backlog as it was used during iteration1, almost all user stories represented in the app’s issues were over-embellished with sub-issues, until work actually began for the implementation of each of the user stories. Going forward, sub-issues will not be added according to the changes in individual files (i.e. creating HTML templates, view functions in routes.py, etc. which are all assumed), but rather more general and high-level integration needs for the app, such as the creation of tables from the UML Diagram not currently present in the database schema, or the general use of a form or the creation of a new page, without specifying each individual step of said process.

All members were cooperative and collaborative when it came to using the product backlog to organize tasks efficiently, but for future iterations, the structure of the product backlog itself should be refined to further streamline the implementation of the necessary user stories.

----
## 4. Iteration 2 - Sprint Backlog

<h3>Iteration 2 User Stories</h3>

<h4>Instructor</h4>

- As an [Instructor], I want to [Reject Student Applications] so that [Students can be notified that they do not meet the Qualifications]. **(Kenerson Cronin)**
- As an [Instructor], I want to [Approve Student Applications] so that [they can be Assigned to my Course Section before being Assigned elsewhere]. **(Kenerson Cronin)**
- As an [Instructor], I want to [View a List of Student PLAship Applicants] so that [I can quickly see if any such students have already been assigned to a different course]. **(Jessica Signore)**
- As an [Instructor], I want to [View the Predefined Lists of Majors, Courses, and Programming Languages]. **(Jessica Signore)**
- As an [Instructor], I want to [Edit the Predefined Lists of Majors, Courses, and Programming Languages] so that [Students and Instructors can select from the most Up-to-Date Listings]. **(Charlie McGill)**

<h4>Student</h4>

- As a [Student], I want to [Remove a Past PLA Position] so that [Instructors can know each PLA position I've been in]. **(Kenerson Cronin)**
- As a [Student], I want to [Select and View the Full Details of a PLA Position from the Position Discovery Page]. **(Charlie McGill)**
	- Will be Implemented using JavaScript.
- As a [Student], I want to [Apply for PLA Positions] so that [Instructors can Accept or Reject my Application]. **(Casey Carta)**
- As a [Student], I want to [See the Status of my Application]. **(Casey Carta)**
- As a [Student], I want to [Withdraw Pending Applications] so that [I can indicate to the Instructor if I am not interested in being assigned that position anymore]. **(Casey Carta)**

<h3>Iteration 2 Extraneous Tasks & Issues</h3>

- Create and Integrate PLAship Application Model to Database Schema. **(Charlie McGill)**
- Verify that when the User enters the add_position page, the user is of the correct type, and redirect if not. **(Jessica Signore)**
- Add @student_only and @instructor_only Decorators. **(Casey Carta)**
