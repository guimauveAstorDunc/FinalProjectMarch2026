# Project Design Document

## PLA Recruiter Assistant
--------
Prepared by:

* `Casey Cartagena`,  `Worcester Polytechnic Institute`
* `Charlie McGill`,   `Worcester Polytechnic Institute`
* `Jessica Signore`,  `Worcester Polytechnic Institute`
* `Kenerson Cronin`,  `Worcester Polytechnic Institute`
---

**Instructor**: Sakire Arslan Ay

---

## Table of Contents
- [1. Introduction](#1-introduction)
- [2. Software Design](#2-software-design)
    - [2.1 Database Model](#21-model)
    - [2.2 Modules and Interfaces](#22-modules-and-interfaces)
    - [2.2.1 Overview](#221-overview)
    - [2.2.2 Interfaces](#222-interfaces)
    - [2.3 User Interface Design](#23-view-and-user-interface-design)
- [3. References](#3-references)
- [Appendix: Grading Rubric](#appendix-grading-rubric)

<a name="revision-history"> </a>

### Document Revision History

| Name | Date | Changes | Version |
| ------ | ------ | --------- | --------- |
|Revision 1 |2026-2-10 |Initial draft | 1.0        |
|      |      |         |         |


# 1. Introduction

This document’s purpose is to outline the design and implementation of the PLA app project. In this document, we discuss the app's design, models, modules, interfaces, routes, and user interface. We will also discuss how and why we decided to make these design choices.

The purpose of the PLA app is to help students find open PLA positions for course sections taught by instructors. Conversely, the app is also intended to help instructors find prospective PLAs to fill open positions. Students will be able to register, sign in, edit their profile, and apply to open positions. Instructors will be able to activate their account from a predefined list of instructor emails, login, add course sections, add PLA positions, view applicants’ profiles, and accept or reject student applicants as PLAs.

# 2. Software Design

Throughout the following section, the term "Predefined List" will be used to refer to data which will be automatically populated into a collection of applicable classes upon each class's creation in the database, and for which all users will be able to select from during the creation or editing of other pieces of the application.

## 2.1 Database Model

- User: Super Class of Student and Instructor.
- Student: First Major User Group.
    - Applies to PLAships.
- Instructor: Second Major User Group.
    - Modifies the Predefined List of Instructors, Courses, Majors, and Programming Languages.
    - Creates Course Sections.
    - Creates PLAship Positions for Students to Apply to.
    - Approves or Reject Student PLA Applications.
- Instructor Data: Auxiliary Class to Assist in Instructor Account Activation.
    - Derived from Predefined List
- Course: Selection from Predefined List.
    - for Students to Indicate Classes they've been a PLA for in the past.
    - for Instructors to Indicate whether Students should have taken the Course with them.
- CourseSection: Represents Individual Sections Taught by a Professor.
    - Basis for when a PLA Position is being offered.
- Application: Open PLA Position for Students to Apply For.
- PastPosition: Past PLA Position that a given Student has held for a specified Course and Instructor.
- ProgramLanguage: Selection from Predefined List.
    - for Students to indicate familiar Programming Languages.
    - for Instructors to Recommend/Require Certain Programming Languages for a PLA Position.
- Major: Selection from Predefined List.
    - for Students to indicate their Major(s).
    - for Instructors to indicate a Preferred Major for PLA Positions.

<kbd>
      <img src="images/UML.png"  border="2">
</kbd>  


## 2.2 Modules and Interfaces

### 2.2.1 Overview

The PLA app will utilize a design with 2 primary modules and an error handler. The auth module will contain the functionality for registering and signing in with both student and instructor accounts. The main module will contain the functionality for the rest of the application's functionality. We are interested in refactoring our code in the future to utilize additional modules to reduce the scope of the main module. The errors module handles errors resulting from other modules.

<kbd>
      <img src="images/components.png"  border="2">
</kbd>  

### 2.2.2 Interfaces

#### 2.2.2.1 \<Main> Routes
     
|    | Methods           | URL Path   | Description  |
|:---|:------------------|:-----------|:-------------|
|1.  | index | / or /index | Home Page |
|2.  | display_student_profile | /student/profile | Student Profile Display Page |
|3.  | edit_student_profile | /student/editprofile | Student Edit Profile Page |
|4.  | display_instructor_profile | /instructor/profile | Instructor Profile Display Page |
|5.  | edit_instructor_profile | /instructor/editprofile | Student Edit Profile Page |
|6.  | add_course_section | /instructor/addsection | Add a Course Section |
|7.  | remove_course_section(section_id) | /instructor/section/<section_id>/remove | Delete a Course Section |
|8.  | add_pla_position | /instructor/addposition | Adds Open PLA Positions for a Couse Section |
|10. | view_student_applications | /instructor/listapplications | View All Student Applications to PLA Positions |
|11. | view_applicant_profile(student_id) | /instructor/<student_id>/applicantprofile | View Profile of a Student Applicant |
|12. | approve(application_id) | /instructor/application/<application_id>/approve | Approve an Application |
|13. | reject(application_id) | /instructor/application/<application_id>/reject | Reject an Application |
|14. | add_past_position | /student/addpastposition | Adds a Student's Past PLA Position |
|15. | remove_pastposition(past_position_id) | /student/pastposition/<past_position_id>/remove | Remove a Past PLA Position |
|16. | recommended_positions | /student/viewrecommended | Student View of Recommended PLA Positoins |
|17. | position_full_details(position_id) | /position/<position_id>/viewdetails | View a PLA Position's Full Details |
|18. | apply(position_id) | /student/position/<position_id>/apply | Apply for a PLA Position |
|19. | view_my_applications | /student/viewapplications | View a Student's Applied Positions |
|20. | withdraw(position_id) | /student/position/<position_id>/withdraw | Withdraw a PLA Position |
|21. | view_predefined_lists | /instrtuctor/predefinedlists | View the Predefined Lists of Majors, Courses, and Programming Languages |
|22. | add_major | /instructor/addmajor | Add a Major to the Predefined List |
|23. | remove_major(major_id) | /instructor/major/<major_id>/remove | Delete a Major from the Predefined List |
|24. | add_course | /instructor/addcourse | Add a Course to the Predefined List |
|25. | remove_course(course_id) | /instructor/course/<course_id>/remove | Delete a Course from the Predefined List |
|26. | add_language | /instructor/addlanguage | Add a Programming Language to the Predefined List |
|27. | remove_language(language_id) | /instructor/language/<language_id>/remove | Delete a Programming Language from the Predefined List |

#### 2.2.2.2 \<Auth> Routes

|   | Methods           | URL Path   | Description  |
|:--|:------------------|:-----------|:-------------|
|1. | login | /user/login | Log In using Username and Password |
|2. | logout | /user/logout | Log Out |
|3. | register | /student/register | Create Student Account |
|4. | activate | /instructor/activate | Create Instructor Account |
|5. | student_sso_login | /student/ssologin | Log In as a Student using Auth0 Single-Sign-On |
|6. | instructor_sso_login | /instructor/ssologin | Log In as an Instructor using Auth0 Single-Sign-On |

### 2.3 User Interface Design 

 * Faculty main page
<kbd>
      <img src="images/InstructorHome.png"  border="2">
  </kbd>

 * Student main page (show how you will display "all positions" vs "recommended positions")
<kbd>
      <img src="images/StudentHome.png"  border="2">
</kbd>
<kbd>
      <img src="images/StudentReccomendations.png"  border="2">
</kbd>
Students Can switch between all positions and recommended positions using the buttons under the page title

 * Faculty creating a position 
<kbd>
       <img src="images/InstructorCreatePosition.png"  border="2">
</kbd>

 * Faculty accepting /rejecting an application
<kbd>
       <img src="images/InstructorApplications.png"  border="2">
</kbd>

 * Student applying a position
<kbd>
       <img src="images/StudentApplication.png"  border="2">
</kbd>

# 3. References

There are no references to cite. No sources outside of work for previous projects from the Software Engineering course were used in the creation of this document.
