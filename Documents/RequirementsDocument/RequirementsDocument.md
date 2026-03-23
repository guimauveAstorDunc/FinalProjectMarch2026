# Software Requirements and Use Cases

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
- [2. Requirements Specification](#2-requirements-specification)
  - [2.1 Customer, Users, and Stakeholders](#21-customer-users-and-stakeholders)
  - [2.2 User Stories](#22-user-stories)
  - [2.3 Use Cases](#23-use-cases)
- [3. User Interface](#3-user-interface)
- [4. Product Backlog](#4-product-backlog)
- [4. References](#4-references)
- [Appendix: Grading Rubric](#appendix-grading-rubric)

<a name="revision-history"> </a>

## Document Revision History

| Name | Date | Changes | Version |
| ------ | ------ | --------- | --------- |
|Revision 1 |2026-2-5 |Initial draft | 1.0        |
|      |      |         |         |
|      |      |         |         |

----
# 1. Introduction

The WPI CS Department relies on undergraduate PLAs to help run its introductory courses and lab sessions. Every year, instructors look for students to fill these positions manually. This web application will improve the PLA recruitment process by creating a portal for students to apply for PLA positions. For instructors, this application will streamline the recruitment process and provide access to a wider talent pool of undergraduate students. Additionally, students will be able to easily view open positions and participate in a fair application process.

----
# 2. Requirements Specification

This section specifies the software product's requirements.

## 2.1 Customer, Users, and Stakeholders

<h3>WPI CS Department</h3>
The WPI CS department oversees a group of Instructors and Students who specialize in Computer Science.

<h3>Student</h3>
WPI students seek out jobs as PLAs to earn money and gain work experience.

<h3>Instructor</h3>
WPI Instructors recruit PLAs to help teach course sections.

----
## 2.2 User Stories


<h3>Students</h3>

1. As a **[Student]**, I want to **[Log In using my Email and Password]**.
1. As a **[Student]**, I want to **[Create a Student Account with my Profile Information]**.
1. As a **[Student]**, I want to **[Log In using Single-Sign-On]** so that **[I can log in using the same set of credentials I use to log into my Google or Microsoft account]**.
1. As a **[Student]**, I want to **[View my Profile]**.
1. As a **[Student]**, I want to **[Edit my Profile]** so that **[I can update my profile information as needed]**.
1. As a **[Student]**, I want to **[View Open PLA Positions]** so that **[I can discover all available PLA positions I might be interested in applying for, and get a quick preview of the most relevant details about the course]**.
1. As a **[Student]**, I want to **[View Recommended PLA Positions]** so that **[I can discover available PLA positions that I am best qualified for]**.
1. As a **[Student]**, I want to **[Select and View the Full Details of a PLA Position from the Position Discovery Page]**.
1. As a **[Student]**, I want to **[Add a Past PLA Position]** so that **[Instructors can know each PLA position I've been in]**.
1. As a **[Student]**, I want to **[Apply for PLA Positions]** so that **[Instructors can Accept or Reject my Application]**.
1. As a **[Student]**, I want to **[View my Applied Positions]** so that **[I can monitor the status of my applications, whether they are Pending, Assigned, or Denied]**.
1. As a **[Student]**, I want to **[Withdraw Pending Applications]** so that **[I can indicate to the Instructor if I am not interested in being assigned that position anymore]**.

<h3>Instructors</h3>

1. As an **[Instructor]**, I want to **[Activate my Preloaded Account]** so that **[I can log in]**.
1. As an **[Instructor]**, I want to **[Log In using my Email and Password]**.
1. As an **[Instructor]**, I want to **[View my Profile]**.
1. As an **[Instructor]**, I want to **[Edit my Profile]** so that **[I can update my profile information as needed]**.
1. As an **[Instructor]**, I want to **[Accept or Reject a Student PLA Application]**.
1. As an **[Instructor]**, I want to **[Add a New Course Section]** in order to **[Establish the Available Sections that PLAs can Apply for]**.
1. As an **[Instructor]**, I want to **[Create PLA Positions]** so that **[I can establish the number of PLAships needed, and so that Students can view the Details of the Course Section and the Corresponding Position, and Apply for them if they meet the requirements]**.
1. As an **[Instructor]**, I want to **[View a List of Student PLAship Applicants]** so that **[I can quickly see if any such students have already been assigned to a different course]**.
1. As an **[Instructor]**, I want to **[View the Profiles of Student Applicants]** so that **[I can get a sense of the Student's Qualifications]**.
1. As an **[Instructor]**, I want to **[Approve Student Applications]** so that **[they can be Assigned to my Course Section before being Assigned elsewhere]**.
1. As an **[Instructor]**, I want to **[Reject Student Applications]** so that **[Students can be notified that they do not meet the qualifications]**.
1. As an **[Instructor]**, I want to **[View the Predefined Lists of Majors, Courses, and Programming Languages]**.
1. As an **[Instructor]**, I want to **[Edit the Predefined Lists of Majors, Courses, and Programming Languages]** so that **[Students and Instructors can select from the most Up-to-Date Listings]**.

----
## 2.3 Use Cases

### Student Use Cases

| Use case # 1      |   |
| ------------------ |--|
| Name              | View your student profile  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in  |
| Exit condition(s)           | enter your reponse here  |
| Flow of events | 1. The student selects the profile button from the task bar **<br>** 2. The system redirects the student to their profile page **<br>** 3. The system retrieves displays the student's username, first name, last name, WPI ID, GPA, and email **<br>** 4. Below the basic information, the system displays a list of the student's majors **<br>** 5. Below the majors, the system displays the student's programming languages **<br>** 6. Below the programming languages, the system displays a table of the student's past PLA positions  |
| Alternative flow of events    | N/A  |
| Iteration #         | 1  |

| Use case # 2      |   |
| ------------------ |--|
| Name              | Edit your student profile  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in, Student is viewing their profile  |
| Exit condition(s)           |  The user's information is updated in the database  |
| Flow of events    | 1. The student presses the edit profile button **<br>** 2. The system redirects the user to the edit profile page and renders an edit profile form **<br>** 3. The student edits their password, name, last name, WPI ID, GPA, and email **<br>** 4. The student selects their majors and programming languages using checkboxes **<br>** 5. The student pressed the submit button **<br>** 6. The system uses the data input by the student to update their information in the database **<br>** 7. The student is redirected to their profile page |
| Alternative Flow of events | In Step 6, the user's email or WPI ID is not unique **<br>** 1. The system displays an error message **<br>** 2. The system redirects the user to their profile page  |
| Iteration #         | 1  |

| Use case # 3      |   |
| ------------------ |--|
| Name              | Add a past PLA position  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in, Student is viewing their profile  |
| Exit condition(s)           |  The user's information is updated in the database  |
| Flow of events    | 1. The student clicks the Add a Past Positions button in their profile **<br>** 2. The system redirects the user to the add past position page and renders a form **<br>** 3. The system displays two dropdowns that include all courses and instructors in the database respectively **<br>** 4. The student selects options from the dropdowns **<br>** 5. The student presses the submit button **<br>** 6. The system adds the past position to the student's data **<br>** 7. The system redirects the user to their profile page  |
| Alternative Flow of events | In step 6, the user already has a position that matches the course and instructor **<br>** 1. The system displays a message informing the student that they has already added the position **<br>** 2. The system redirects the user to their profile page  |
| Iteration #         | 1  |

| Use case # 4      |   |
| ------------------ |--|
| Name              | View open PLA positions  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in  |
| Exit condition(s)           | A list of open positions is displayed  |
| Flow of events | 1. Student opens the All Positions page **<br>** 2. The system retrieves the open PLA positions **<br>** 3. The system displays a list of positions with course number, section, course title, instructor, and term offered |
| Alternative flow of events    | N/A  |
| Iteration #         | 1  |

| Use case # 5      |   |
| ------------------ |--|
| Name              | View reccommended PLA positions  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in  |
| Exit condition(s)           | enter your reponse here  |
| Flow of events | 1. Student opens the reccomended positions page **<br>** 2. The system retrieves the open PLA positions **<br>** 3. The system sorts the positions according to how well the student aligns with the position criteria **<br>** 4. The system displays a sorted list of positions with course number, section, course title, instructor, and term offered  |
| Alternative flow of events    | N/A  |
| Iteration #         | 2  |

| Use case # 6      |   |
| ------------------ |--|
| Name              | Apply for PLA positions  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in, Student is viewing a list of PLA positions  |
| Exit condition(s)           | The application is added to the database  |
| Flow of events | 1. The student presses the apply button next to the listed position **<br>** 2. The system redirects the user to an application page **<br>** 3. The system displays detailed information about the position **<br>** 4. The system retrieves information about the student's past enrollment in the course **<br>** 5. The system displays the grade, instructor, and term of past enrollments or pla positions in the course **<br>** 6. The student presses the apply button **<br>** 7. The system adds the application to the database **<br>** 8. The system displays a message that the application has been submitted **<br>** 7. The system redirects the user to their Applied Positions page  |
| Alternative flow of events    | In step 7, the student has already applied for this position **<br>** 1. The system displays a message that the student already has applied for this position **<br>** 2. The system redirects the user to their Applied Positions page  |
| Iteration #         | 3  |

| Use case # 7      |   |
| ------------------ |--|
| Name              | View Applied Positions  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in, Student opens the Applied Positions page  |
| Exit condition(s)           | List of Applied Positions is displayed  |
| Flow of events | 1. The system retrieves all positions the student has applied to from the database **<br>** 2. The System displays a list of applied positions with their application status such as Pending, Applied, and Denied **<br>** 3. The system renders a withdraw button on pending applications  |
| Alternative flow of events    | N/A  |
| Iteration #         | 3  |

| Use case # 8      |   |
| ------------------ |--|
| Name              | Withdraw pending application  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in, student is viewing Applied Positions, The position is pending  |
| Exit condition(s)           | enter your reponse here  |
| Flow of events | 1. The student presses the withdraw button on the application **<br>** 2. The system removes the application from the database **<br>** 3. The system reloads the Applied Positions page  |
| Alternative flow of events    | In Step 2, the application is not in the database **<br>** 1. The system displays an error message **<br>** 2. The system reloads the Applied Positions page  |
| Iteration #         | 2  |

| Use case # 9      |   |
| ------------------ |--|
| Name              | Remove a past PLA position  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in, Student is viewing their profile  |
| Exit condition(s)           |  The user's information is updated in the database  |
| Flow of events    | 1. The student clicks the remove button on a past position **<br>** 2. The system removes the past position from the database **<br>** 3. The system reloads the profile page |
| Alternative Flow of events | In step 2, the past position is not in the database **<br>** 1. The system displays a message informing the student that the position does not exist **<br>** 2. The system reloads their profile page  |
| Iteration #         | 3  |

| Use case # 10      |   |
| ------------------ |--|
| Name              | View details of a PLA position  |
| Participating actor  | student  |
| Entry condition(s)     | Student is logged in |
| Exit condition(s)           |  The user clicks to return to a differnt page  |
| Flow of events    | 1. The student clicks the applications page **<br>** 2. The system pulls up the open applications and displays their course number, name, term, and instuctor as well as a more information button **<br>** 3. The student clicks on the more information button **<br>** 4. The system pulls up all information on the course listing as well as the apply button **<br>**  |
| Alternative Flow of events | In step 3, the student decides to click to the home page **<br>** 1. The system displays the home page   |
| Iteration #         | 1  |

### Instructor Use Cases

| Use case # 3      |   |
| ------------------ |--|
| Name              | View Instructor profile  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in  |
| Exit condition(s)           | Instructor profile is displayed successfully |
| Flow of events | 1. The instructor selects the profile button from the task bar **<br>** 2. The system redirects to the profile page **<br>** 3. The system retrieves and displays the instructor's username, first name, last name, WPI ID, and email. |
| Alternative flow of events    | Instructor is not logged in **<br>** 1. The system displays an error message saying you are not logged in and cannot access this profile and redirects to the login page. **<br>** System fails to retrieve or load profile data **<br>** 1. Display error message saying failed to load data.  |
| Iteration #         | 1  |

| Use case # 4      |   |
| ------------------ |--|
| Name              | Edit Instructor Profile  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in, Instructor is viewing their profile  |
| Exit condition(s)           | Instructor password is updated successfully and displayed |
| Flow of events | 1. The instructor selects the edit profile button at the bottom of the view profile page. **<br>** 2. The system redirects to the edit profile page. **<br>** 3. The system displays a form to change the instructor's password by entering current password and a new password. **<br>** 4. The instructor clicks submit and the system redirects to the profile page. |
| Alternative flow of events    | Instructor is not logged in **<br>** 1. The system displays an error message saying you are not logged in and cannot access or edit this profile, and redirects to the login page. **<br>** The instructor inputs the incorrect password **<br>** 1. Display error message saying failed to update password, inputted incorrect password.  |
| Iteration #         | 1  |

| Use case # 5      |   |
| ------------------ |--|
| Name              | Approve or Reject PLA Application  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in <br> Instructor is viewing full PLAship application  |
| Exit condition(s)           | Status of PLA Application is properly updated to "Denied", "Assigned", or error is correctly handled and displayed. |
| Flow of events | 1. The instructor selects the "View Full Application" button from the PLA Applications page. **<br>** 2. The system redirects to a page displaying PLA application details. **<br>** 3. The instructor clicks the "Approve" or "Reject" button. **<br>** 4. The system updates the PLA Applications status accordingly. |
| Alternative flow of events    | Student is already assigned to a PLA position **<br>** 1. The system displays an error message saying this student is assigned to the maximum number of PLA positions (1) and redirects to the View Application page. **<br>** The system fails to update the PLA application's status **<br>** 1. Display error message accordingly.  |
| Iteration #         | 2  |

| Use case # 6      |   |
| ------------------ |--|
| Name              | Add Course Section  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in <br> Instructor is viewing Instructor home page  |
| Exit condition(s)           | Course section is correctly added and displayed on instructor's home page |
| Flow of events | 1. The instructor selects the "Create Course Section" button from the Instructor home page. **<br>** 2. The system redirects to the create course section page. **<br>** 3. The instructor can input the course from the predetermined list of courses and enter the course section number as well as the academic term. **<br>** 4. The instructor clicks submit. **<br>** 5. The system redirects to the Instructor home page displaying the previous and newly added course sections. |
| Alternative flow of events    | The course section is not unique/already inputted to the database. **<br>** 1. The system displays an error message saying this course section has already been added and redirects to the instructor home page. **<br>** The system fails to add the new course section **<br>** 1. Display error message and redirect to create course section page.  |
| Iteration #         | 2  |


| Use case # 7      |   |
| ------------------ |--|
| Name              | Create PLA Position  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in <br> Instructor is viewing Instructor home page  |
| Exit condition(s)           | PLA Position is created and associated with the correct course section |
| Flow of events | 1. In the instructor home page, the instructor selects the course for which they want to create a PLA position for. **<br>** 2. The system redirects to the desired course section page. **<br>** 3. The instructor clicks the "Create PLA Position" button. **<br>** 4. The system redirects to the Create PLA Position page. **<br>** 5. The instructor can input additional information about the PLA position for the selected course section - required number of PLAs needed for the course section, the requirements and qualifications needed for the PLAship including number of work hours per week, preferred student major, minimum required GPA, expected programming language experience (can be one or multiple), and a yes/no requirement to have taken the course with the same instructor. **<br>** 6. The instructor clicks submit. **<br>** 7. The system creates the PLA position under the course section and redirects to the Instructor home page displaying their course sections. |
| Alternative flow of events    | The PLA position is not unique/already exists in the database. **<br>** 1. The system displays an error message saying this PLA position has already been added and redirects to the create PLA position page. **<br>** The system fails to add the new PLA position **<br>** 1. Display error message and redirect to PLA position creation page.  |
| Iteration #         | 2  |


| Use case # 8      |   |
| ------------------ |--|
| Name              | view a list of student student PLA applicants  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in |
| Exit condition(s)           |  The user clicks to a differnt page  |
| Flow of events    | 1. The instructor clicks the applications page **<br>** 2. The system pulls up the current applications for the instructors class as well as the students names **<br>**   |
| Alternative Flow of events | In step 2, the instuctor decides to click on the home page **<br>** 1. The system displays the home page   |
| Iteration #         | 2  |

| Use case # 9      |   |
| ------------------ |--|
| Name              | view a profile of a student applicant  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in |
| Exit condition(s)           |  The user clicks to a differnt page  |
| Flow of events    | 1. The instructor clicks the applications page **<br>** 2. The system pulls up the current applications for the instructors class as well as the students names **<br>** 3. The instuctor clicks on the more information button **<br>** 4. The system pulls up the information on the student applicant **<br>**  |
| Alternative Flow of events | In step 3, the instuctor decides to click on the home page **<br>** 1. The system displays the home page   |
| Iteration #         | 3  |

| Use case # 10      |   |
| ------------------ |--|
| Name              | Approve a student application  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in |
| Exit condition(s)           |  The application is accepted and the student application status is updated to accepted position  |
| Flow of events    | 1. The instructor clicks the applications page **<br>** 2. The system pulls up the current applications for the instructors class as well as the students names **<br>** 3. The instuctor clicks on the more information button **<br>** 4. The system pulls up the information on the student applicant **<br>**  5. The instructor clicks on the accept applicant button **<br>** 6. The system adds the student to the instrcutors current PLAs and updates the student's application as accepted **<br>** |
| Alternative Flow of events | In step 5, the instuctor clciks on the reject button **<br>** 1. The system removes the application from the instructors applications and removes the application from the students current applications   |
| Iteration #         | 2  |

| Use case # 11      |   |
| ------------------ |--|
| Name              | Reject a student application  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in |
| Exit condition(s)           |  The application is rejected and the student application status is updated to rejected position  |
| Flow of events    | 1. The instructor clicks the applications page **<br>** 2. The system pulls up the current applications for the instructors class as well as the students names **<br>** 3. The instuctor clicks on the more information button **<br>** 4. The system pulls up the information on the student applicant **<br>**  5. The instructor clicks on the reject applicant button **<br>** 6. The system removes the student from the instrcutors current PLAs applicants and updates the student's application as rejected **<br>** |
| Alternative Flow of events | In step 6, the instuctor clciks on the accept button **<br>** 1. The system adds the application from the instructors applications and accepts the application from the students current applications   |
| Iteration #         | 2  |

| Use case # 12      |   |
| ------------------ |--|
| Name              | view the lists of majors, courses, and programming languages  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in |
| Exit condition(s)           |  The user clicks off to a differnt page  |
| Flow of events    | 1. The instructor clicks the manage data page **<br>** 2. The system pulls up the lists of current courses, majors, and programming languages and displays them **<br>** |
| Alternative Flow of events | In step 1, the instuctor clicks on the home page **<br>** 1. The system pulls up the home page and displays it   |   |
| Iteration #         | 3  |

| Use case # 13      |   |
| ------------------ |--|
| Name              | edit the lists of majors, courses, and programming languages  |
| Participating actor  | Instructor  |
| Entry condition(s)     | Instructor is logged in |
| Exit condition(s)           |  The major, course, or programming language is edited  |
| Flow of events    | 1. The instructor clicks the manage data page **<br>** 2. The system pulls up the lists of current courses, majors, and programming languages and displays them **<br>** 3. The instructor clicks the edit button on a course **<br>** 4. The system pulls up the edit course page where the course data is displayed and able to be editied **<br>** 5. The instuctor changes the name of a course and clicks submit **<br>** 6. The system updates the course name and redirects back to the manage data page **<br>** |
| Alternative Flow of events | In step 3, the instuctor clicks the remove button on a course **<br>** 1. The system deletes the course and redirects to the updated manage data page where that course is now gone   |   |
| Iteration #         | 3  |


----
## 2.4 Additional Requirements

A predefined list of Course Instructor Emails, Student Majors, Course Numbers, Programming Languages will be stored in the app, and will be edited by Faculty.

The application should create accounts for all instructors who will use the system based on the aforementioned list of Instructor emails. All Instructor accounts will be considered inactive by default until activated by the respective Instructor.

The application must include at least two javascript features that improve the user experience.

----

# 3. User Interface
  
  <h3>Student Home Page</h3>
  <kbd>
      <img src="images/recDoc/StudentHome.png"  border="2">
  </kbd>

  
  <h3>Student Profile Page</h3>
  <kbd>
      <img src="images/recDoc/StudentProfile.png"  border="2">
  </kbd>
  

  <h3>Student Applications Page</h3>
  <kbd>
      <img src="images/recDoc/StudentApplications.png"  border="2">
  </kbd>

  <h3>Instructor Home Page</h3>
  <kbd>
      <img src="images/recDoc/InstructorHome.png"  border="2">
  </kbd>
  
  <h3>Instructor Profile Page</h3>
  <kbd>
      <img src="images/recDoc/InstructorProfile.png"  border="2">
  </kbd>

  <h3>Instructor Applications Page</h3>
  <kbd>
      <img src="images/recDoc/InstructorApplications.png"  border="2">
  </kbd>

  <h3>Instructor Data Management Page</h3>
  <kbd>
      <img src="images/recDoc/InstructorManage.png"  border="2">
  </kbd>

----
# 4. Product Backlog

The link to our team's GitHub repo issues page has been removed due to being inaccessible outside of the organization where this application was developped.

----
# 5. References

No references were used in this draft of the requirements and use cases document.