# Project Group Report - 2
## Team: `<Team-14>`
List team members and their GitHub usernames
* `Casey Cartagena`,`caseyCarta`
* `Charlie McGill`,`CDMcGill`
* `Jessica Signore`,`jsignore123`
* `Kenerson Cronin`,`kenerson-cronin`
---
**Instructor**: Sakire Arslan Ay
----
## 1. Iteration 2 - Summary
* List the user stories completed in `Iteration-2`. Mention who worked on those
user stories.


<h4>Students</h4>

- As a [Student], I want to [Withdraw Pending Applications] so that [I can indicate to the Instructor if I am not interested in being assigned that position anymore]. **(Casey Carta)**
- As a [Student], I want to [Add a Past PLA Position] so that [Instructors can know each PLA position I've been in]. **(Jessica Signore)**
- As a [Student], I want to [Remove a Past PLA Position from my Profile] so that [Instructors can know each PLA position I've been in]. **(Jessica Signore)**
- As a [Student], I want to [Select and View the Full Details of a PLA Position from the Position Discovery Page]. **(Charlie McGill)**
- As a [Student], I want to [Apply for PLA Positions] so that [Instructors can Accept or Reject my Application]. **(Casey Carta)**
- As a [Student], I want to [View my Applied Positions] so that [I can monitor the status of my applications, whether they are Pending, Assigned, or Denied]. **(Kenerson Cronin)**
- As a [Student], I want to [See the Status of my Application]. **(Casey Carta)**

<h4>Instructors</h4>

- As an [Instructor], I want to [Edit the Predefined Lists of Majors, Courses, and Programming Languages] so that [Students and Instructors can select from the most Up-to-Date Listings]. **(Jessica Signore, Charlie McGill)**
- As an [Instructor], I want to [View the Predefined Lists of Majors, Courses, and Programming Languages]. **(Charlie McGill)**
- As an [Instructor], I want to [View a List of Student PLAship Applicants] so that [I can quickly see if any such students have already been assigned to a different course]. **(Jessica Signore)**
- As an [Instructor], I want to [Approve Student Applications] so that [they can be Assigned to my Course Section before being Assigned elsewhere]. **(Kenerson Cronin)**
- As an [Instructor], I want to [Reject Student Applications] so that [Students can be notified that they do not meet the qualifications]. **(Kenerson Cronin)**
- As an [Instructor], I want to [Accept or Reject a Student PLA Application]. **(Kenerson Cronin)**
- As an [Instructor], I want to [View the PLA Positions I Created] so that [I can Review the Position's Requirements, Recommendations, and Student Applicants]. **(Charlie McGill)**

<h4>Miscellaneous Implementation Tasks</h4>

- [Instructor] View Applications - don't let instructors approve applications of students who already have a pla position (display whether student is assigned to a pla position already or not) **(Jessica Signore)**
- Verify that when the User enters the add_position page that current_user is the correct type, and redirect if not. **(Jessica Signore)**
- Convert Application Details Page to Dropdown using JavaScript. **(Charlie McGill)**
- Create and Integrate PLAship Application Model to Database Schema. **(Casey Carta)**
- Add @student_only and @instructor_only Decorators. **(Casey Carta)**

## 2. Iteration 2 - Sprint Retrospective

Overall this iteration went well. We have added user story issues and closed them. One thing we could do better is ensuring that tasks are divided early on. Also it would be beneficial if we started working on issues earlier. It was a bit confusing for us because iteration 2 requirements were different between the project 1 term project pdf with requirements and the project 2 demos requirements. We realized at the last minute that there were things that we had to to and things that we had already done. We would’ve appreciated it if the requirements for these had been aligned. Merging was a bit smoother than with iteration 1 though, which streamlined the process of combining our efforts.

----
## 3. Product Backlog Refinement

The product backlog now employs a hierarchy, where "Features" group many similar Tasks and User Stories, and User Stories themselves can be considered "Tasks" if the issue itself is simple enough to implemented with one commit, or if the issue is deemed simple enough not to need any further decomposition into more specific sub-issues. Likewise, Tasks, whether they are also User Stories or not, are the simplest and most foundational issues, which were used to represent the bulk of the incremental progress made on the iteration.

Aside from those restructuring decisions, the product backlog mostly faced innocuous changes in the form of reassiging particular Tasks to different teammates as communicated and agreed upon via Discord as a team.
	
----
## 4. Iteration 3 - Sprint Backlog
Include a draft of your `Iteration-3 sprint backlog`.
* List the user stories you plan to complete in `Iteration-3`. Make sure to break
down the larger user stories into smaller size stories. Mention the team member(s)
who will work on each user story.
* Make sure to update the "issues" on your GitHub repo accordingly.

- Recommended PLA Positions **(Feature: Kenerson Cronin, Jessica Signore, Casey Carta)**
- As an [Instructor], I want to [View the Profiles of Student Applicants] so that [I can get a sense of the Student's Qualifications]. **(Casey Carta)**
- Create JavaScript Dropdown for Student Profile Summaries **(Task: Casey Carta)**
- As an [Instructor], I want to [Log In using Single-Sign-On] so that [I can log in using the same set of credentials I use to log into my Google or Microsoft account].
- As a [Student], I want to [Log In using Single-Sign-On] so that [I can log in using the same set of credentials I use to log into my Google or Microsoft account].
- As a [Student], I want to [View Recommended PLA Positions] so that [I can discover available PLA positions that I am best qualified for].
Task - Implement Testing
