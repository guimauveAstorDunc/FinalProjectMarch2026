from app import  db
from app.main.models import Application, Course, CourseSection, Student, Major, Position, PastPosition, ProgramLanguage
from app.main.forms import ApplyForm, CourseForm, CourseSectionForm, StudentEditForm, InstructorEditForm, EmptyForm, PastPLAForm, NewPositionForm, NewCourseForm, NewMajorForm, NewLangForm, PositionEditForm
from app.main import main_blueprint as main
from flask import render_template, flash, redirect, url_for, request, jsonify
from flask_login import  current_user, login_required
from functools import wraps
from sqlalchemy import text
import sqlalchemy as sqla

# @instructor_only and @student_only Decorators
def instructor_only(func):
    @wraps(func)
    def instructor_check(*args, **kwargs):
        if current_user:
            if current_user.is_instructor():
                return func(*args, **kwargs)
            else:
                flash("Your account cannot access content for Instructors.")
                return redirect(url_for('main.index'))
    return instructor_check
def student_only(func):
    @wraps(func)
    def student_check(*args, **kwargs):
        if current_user:
            if current_user.is_student():
                return func(*args, **kwargs)
            else:
                flash("Your account cannot access content for Students.")
                return redirect(url_for('main.index'))
    return student_check

# Major -> Course -> CourseSection -> Positions Deletion Helpers
def delete_position(position):
    for application in position.get_all_applications():
        position.applications.remove(application)
        db.session.delete(application)
    for programLang in position.get_langs():
        position.expected_programming_langs.remove(programLang)
    for pla in position.get_plas():
        position.plas.remove(pla)
    db.session.delete(position)
    db.session.commit()
def delete_section(section):
    for position in section.get_positions():
        delete_position(position)
    db.session.delete(section)
    db.session.commit()
def delete_course(course):
    for section in course.get_sections():
        delete_section(section)
    db.session.delete(course)
    db.session.commit()
def delete_major(major):
    for course in major.get_courses():
        delete_course(course)
    for student in major.get_students():
        major.students_in_major.remove(student)
    db.session.delete(major)
    db.session.commit()

def get_recommended_positions(positions):
    # list of tuples - position & score (criteria matched)
    rankings = []
    other_positions = []
    rec_positions = []

    for position in positions:
        score = 0

        # add 2 if major matches
        for m in current_user.get_majors():
            if m.id == position.major_id:
                #print("\n\n~~~ DEBUG \n" + "+2 - major matches" + "\n\n~~~~~~~~~~~~~~~~~~~~")
                score += 2
        
        # add 1 for each language matching
        for p in current_user.get_program():
            for p2 in position.get_langs():
                if p.id == p2.id:
                    score += 1
        
        # past positions
        for p in current_user.get_past_plaships():
            if p.course_id == position.section.course_id:
                score += 2
            if p.instructor_id == position.section.instructor_id:
                score += 2
            if p.course.major_id == position.preferred_major.id:
                score += 1
        
        # -1 if low GPA
        if current_user.gpa < position.min_GPA:
            score -=1

        # -2 if position full
        if not position.not_full():
            score -=2

        # add 1 is student received an A
        # query student applications for this position - check application.prev_grade
        # didnt have time for this
        # add tuple
        if score > 0:
            rankings.append( (score, position) )
        else:
            other_positions.append(position)

    # sort rankings
    rankings = sorted(rankings,key = lambda s: s[0], reverse= True)
    
    return rankings, other_positions



@main.route('/', methods=['GET'])
@main.route('/index', methods=['GET'])
@login_required
def index():
    positions = db.session.scalars(sqla.select(Position)).all()
    other_positions = [] 
    rec_positions = []

    if current_user.is_student():
        rankings, other_positions = get_recommended_positions(positions)

        # add rankings
        for r in rankings:
            rec_positions.append(r[1])

    remove_section_form = EmptyForm()
    apply_form = EmptyForm()
    query = sqla.select(Course)
    courses = db.session.scalars(query)
    students = db.session.scalars(sqla.select(Student))
    return render_template('index.html',
                           title = "Course List",
                           courses = courses,
                           students = students,
                           remove_section_form = remove_section_form,
                           apply_form = apply_form,
                           positions = other_positions, # = other_positions errors tests
                           rec_positions = rec_positions)

@main.route('/student/profile', methods = ['GET'])
@login_required
@student_only
def display_student_profile():
    empty_form = EmptyForm()
    return render_template('display_student_profile.html',
                           title = 'Display Profile',
                           student = current_user,
                           form = empty_form)

@main.route('/instructor/profile', methods = ['GET'])
@login_required
@instructor_only
def display_instructor_profile():
    empty_form = EmptyForm()
    return render_template('display_instructor_profile.html',
                           title = 'Display Profile',
                           instructor = current_user,
                           remove_section_form = empty_form)

@main.route('/instructor/section/<section_id>/remove', methods=['POST'])
@login_required
@instructor_only
def remove_course_section(section_id):
    section = db.session.get(CourseSection, section_id)
    title = section.get_section_name()
    current_user.sections.remove(section)
    db.session.delete(section)
    db.session.commit()
    flash(f"The section {title} has been deleted.")
    return redirect(url_for('main.index'))

@main.route('/student/editprofile', methods = ['GET', 'POST'])
@login_required
@student_only
def edit_student_profile():
    eform = StudentEditForm()
    if request.method == 'POST':
        if eform.validate_on_submit():
            current_user.firstname = eform.firstname.data 
            current_user.lastname = eform.lastname.data
            current_user.email = eform.email.data
            current_user.gpa = eform.gpa.data
            current_user.set_password(eform.password.data)
            
            for m in current_user.get_majors():
                current_user.majors_of_student.remove(m)
            for m in eform.majors.data:
                current_user.majors_of_student.add(m)

            for p in current_user.get_program():
                current_user.programs_of_student.remove(p)
            for p in eform.programming.data:
                current_user.programs_of_student.add(p)

            db.session.add(current_user)
            db.session.commit()
            flash("Your changes have been saved.")
            return redirect(url_for('main.display_student_profile'))
        else:
            request.method = 'GET'

    elif request.method == 'GET':
        eform.firstname.data = current_user.firstname
        eform.lastname.data = current_user.lastname
        eform.email.data = current_user.email
        eform.gpa.data = current_user.gpa
        for m in current_user.get_majors():
            eform.majors.data.append(m)
    else:
        pass

    return render_template('edit_student_profile.html', title='Edit Profile', form=eform)

@main.route('/instructor/editprofile', methods = ['GET', 'POST'])
@login_required
@instructor_only
def edit_instructor_profile():
    eform = InstructorEditForm()
    if request.method == 'POST':
        if eform.validate_on_submit():
            current_user.firstname = eform.firstname.data 
            current_user.lastname = eform.lastname.data
            current_user.email = eform.email.data
            current_user.set_password(eform.password.data)
            db.session.add(current_user)
            db.session.commit()
            flash("Your changes have been saved.")
            return redirect(url_for('main.display_instructor_profile'))
        else:
            request.method = 'GET'

    elif request.method == 'GET':
        eform.firstname.data = current_user.firstname
        eform.lastname.data = current_user.lastname
        eform.email.data = current_user.email
    else:
        pass

    return render_template('edit_instructor_profile.html', title='Edit Profile', form=eform)

@main.route('/instructor/addsection', methods=['GET', 'POST'])
@login_required
@instructor_only
def add_course_section():
    sectionForm = CourseSectionForm()
    if sectionForm.validate_on_submit():
        section = CourseSection(section = sectionForm.section.data,
                                term = sectionForm.term.data,
                                course_id = sectionForm.course.data.id,
                                instructor_id = current_user.id,
                                course = db.session.get(Course, sectionForm.course.data.id),
                                instructor = current_user)
        db.session.add(section)
        section.add_section_to_parents()
        db.session.commit()
        flash(f"You are now the instructor of the course section {section.course.major.name} {section.course.coursenum}-{section.term}-{section.section}!")
        return redirect(url_for('main.index'))
    return render_template('add_course_section.html', title='Add Course Section', form=sectionForm)

@main.route('/instructor/addposition', methods=['GET', 'POST'])
@login_required
@instructor_only
def add_pla_position():
    positionForm = NewPositionForm()
    if positionForm.validate_on_submit():
        position = Position(section = positionForm.section.data,
                            plas_needed = positionForm.plas.data,
                            hours_per_week = positionForm.hours.data,
                            min_GPA = positionForm.gpa.data,
                            preferred_major = positionForm.majors.data,
                            same_instructor_requirement = True,
                            section_id = positionForm.section.data.id)
        for p in positionForm.programming.data:
            position.expected_programming_langs.add(p)
        db.session.add(position)
        
        db.session.commit()
        flash(f"You have added a new pla position!")
        return redirect(url_for('main.index'))
    return render_template('new_position.html', title='Add PLA Position', form=positionForm)

@main.route('/student/addpastposition', methods=['GET', 'POST'])
@login_required
@student_only
def add_past_position():
    pform = PastPLAForm()
    if pform.validate_on_submit():
        p = PastPosition(
            course_id = pform.course.data.id,
            instructor_id = pform.instructor.data.id,
            student_id = current_user.id,
            term = pform.term.data)

        thepastplaship = db.session.scalars(sqla.Select(PastPosition).where(PastPosition.course_id == p.course_id).where(PastPosition.instructor_id == p.instructor_id).where(PastPosition.student_id == p.student_id)).first()
        if(thepastplaship is None):
            db.session.add(p)
            db.session.commit()
            flash(f"You've added a past PLAship for {pform.course.data.title} under Instructor {pform.instructor.data.firstname} {pform.instructor.data.lastname}!")
            return redirect(url_for('main.display_student_profile'))
        else:
            flash("You've already added this PLAship!")
            return redirect(url_for('main.add_past_position'))

    return render_template('add_past_position.html', title='Add Past PLAship', form=pform)

@main.route('/student/pastposition/<past_position_id>/remove', methods=['GET', 'POST'])
@login_required
@student_only
def remove_pastposition(past_position_id):
    thepastplaship = db.session.scalars(sqla.select(PastPosition).where(PastPosition.id == past_position_id)).first()

    if(thepastplaship is not None):
        flash(f"You've removed your past PLAship for {thepastplaship.course.title} under Instructor {thepastplaship.instructor.firstname} {thepastplaship.instructor.lastname}!")
        db.session.delete(thepastplaship)
        db.session.commit()
        return redirect(url_for('main.display_student_profile'))
    flash("The past PLAship you are trying to delete does not exist!")
    return redirect(url_for('main.display_student_profile'))

@main.route('/student/positiondetails/<position_id>', methods=['GET', 'POST'])
@login_required
@student_only
def plaship_full_details(position_id):
    apply_form = EmptyForm()
    position = db.session.get(Position, position_id)
    return render_template('plaship_full_details.html', position=position, form=apply_form)

@main.route('/student/position/<position_id>/apply', methods=['GET', 'POST'])
@login_required
@student_only
def apply(position_id):
    position = db.session.get(Position, position_id)
    section = position.section
    aform = ApplyForm()
    query = sqla.select(PastPosition) \
            .where(PastPosition.student_id == current_user.id) \
            .where(PastPosition.course_id == section.course_id)
    pastPlaship = db.session.scalars(query).first()
    served_huh = pastPlaship is not None
    if request.method == 'GET':
        if served_huh:
            aform.instructor.data = f"{pastPlaship.instructor.firstname} {pastPlaship.instructor.lastname}"
    if aform.validate_on_submit():
        new_application = Application(status = "Pending",
                                      applicant_id = current_user.id,
                                      position_id = position.id,
                                      prev_grade = aform.prev_grade.data,
                                      prev_instructor = aform.instructor.data,
                                      term_enrolled = aform.term.data,
                                      served_as_pla = served_huh,
                                      served_term = pastPlaship.term if served_huh else '',
                                      applicant = current_user,
                                      position = position)
        db.session.add(new_application)
        position.applications.add(new_application)
        current_user.applications.add(new_application)
        db.session.commit()
        flash(f"You have successfully applied to {section.get_section_name()}!")
        return redirect(url_for('main.index'))
    return render_template('apply.html',
                           title = 'Apply',
                           position = position,
                           section = section,
                           apply_form = aform)

@main.route('/student/position/<position_id>/withdraw', methods=['POST'])
@login_required
@student_only
def withdraw(position_id):
    position = db.session.get(Position, position_id)
    app = position.get_application(current_user.id)
    position.applications.remove(app)
    current_user.applications.remove(app)
    db.session.delete(app)
    db.session.commit()
    flash(f"You have successfully withdrawn your application from {position.section.get_section_name()}.")
    return redirect(url_for('main.index', position_id=position_id))

@main.route('/instructor/predefinedlists', methods=['GET', 'POST'])
@login_required
@instructor_only
def view_predefined_lists():
    empty_form = EmptyForm()
    query = sqla.select(Course)
    courses = db.session.scalars(query)
    query = sqla.select(Major)
    majors = db.session.scalars(query)
    query = sqla.select(ProgramLanguage)
    langs = db.session.scalars(query)
    return render_template('predefined_lists.html',
                           title = "Data Lists",
                           courses = courses,
                           majors = majors,
                           langs = langs,
                           remove_form = empty_form)

@main.route('/course/<course_id>/remove', methods=['POST'])
@login_required
@instructor_only
def remove_course(course_id):
    course = db.session.get(Course, course_id)
    coursetitle = course.get_formal_name()
    delete_course(course)
    flash(f"The course {coursetitle} has been successfully deleted.")
    return redirect(url_for('main.view_predefined_lists'))

@main.route('/major/<major_id>/remove', methods=['POST'])
@login_required
@instructor_only
def remove_major(major_id):
    major = db.session.get(Major, major_id)
    delete_major(major)
    flash(f"The major {major.department} has been successfully deleted.")
    return redirect(url_for('main.view_predefined_lists'))

@main.route('/programlanguage/<lang_id>/remove', methods=['POST'])
@login_required
@instructor_only
def remove_program_lang(lang_id):
    lang = db.session.get(ProgramLanguage, lang_id)
    for student in lang.get_students():
        lang.students_in_program.remove(student)
    for position in lang.get_positions():
        lang.positions_in_program.remove(position)
    db.session.delete(lang)
    db.session.commit()
    flash(f"The Programming Language {lang.name} has successfully been deleted.")
    return redirect(url_for('main.view_predefined_lists'))

@main.route('/course/create', methods=['GET', 'POST'])
@login_required
@instructor_only
def create_course():
    cform = NewCourseForm()
    if cform.validate_on_submit():
        course = Course(major_id = cform.major.data.id,
                        coursenum = str(cform.coursenum.data),
                        title = cform.title.data)
        db.session.add(course)
        db.session.commit()
        flash(f"You have added the course {course.get_formal_name()} to the list of Courses!")
        return redirect(url_for('main.view_predefined_lists'))
    return render_template('new_course.html', title='Add Course', form=cform)

@main.route('/major/create', methods=['GET', 'POST'])
@login_required
@instructor_only
def create_major():
    mform = NewMajorForm()
    if mform.validate_on_submit():
        major = Major(name = mform.name.data,
                      department = mform.department.data)
        db.session.add(major)
        db.session.commit()
        flash(f"You have added the {major.department} major to the list of majors!")
        return redirect(url_for('main.view_predefined_lists'))
    return render_template('new_major.html', title='Add Major', form=mform)

@main.route('/programlanguage/create', methods=['GET', 'POST'])
@login_required
@instructor_only
def create_lang():
    lform = NewLangForm()
    if lform.validate_on_submit():
        lang = ProgramLanguage(name = lform.name.data)
        db.session.add(lang)
        db.session.commit()
        flash(f"You have added {lang.name} to the list of programming languages!")
        return redirect(url_for('main.view_predefined_lists'))
    return render_template('new_lang.html', title='Add Programming Language', form=lform)
    return redirect(url_for('main.index', position_id=position_id))

@main.route('/course/<course_id>/edit', methods=['GET', 'POST'])
@login_required
@instructor_only
def edit_course(course_id):
    course = db.session.get(Course, course_id)
    cform = NewCourseForm()

    if request.method == 'POST':
        if cform.validate_on_submit():
            course.major_id = cform.major.data.id
            course.coursenum = cform.coursenum.data
            course.title = cform.title.data
            db.session.add(course)
            db.session.commit()
            flash(f"You have edited the course {course.get_formal_name()}.")
            return redirect(url_for('main.view_predefined_lists'))
    else:
        if course is not None:
            cform.major.data = course.major
            cform.coursenum.data = str(course.coursenum)
            cform.title.data = course.title
            return render_template('new_course.html', title='Edit Course', form=cform)
        else:
            flash("Cannot edit course that does not exist!")
            return redirect(url_for('main.view_predefined_lists'))
    
    return render_template('new_course.html', title='Edit Course', form=cform)
    
    

@main.route('/major/<major_id>/edit', methods=['GET', 'POST'])
@login_required
@instructor_only
def edit_major(major_id):
    mform = NewMajorForm()
    major = db.session.get(Major, major_id)

    if request.method == 'POST':
        if mform.validate_on_submit():
            major.name = mform.name.data
            major.department = mform.department.data
            db.session.commit()
            flash(f"You have edited the {major.department} major.")
    else:
        if major is not None:
            mform.name.data = major.name
            mform.department.data = major.department
            return render_template('new_major.html', title='Edit Major', form=mform)
        else:
            flash("Cannot edit a major that does not exist!")
            return redirect(url_for('main.view_predefined_lists'))
    
    return redirect(url_for('main.view_predefined_lists'))
    

@main.route('/programlanguage/<lang_id>/edit', methods=['GET', 'POST'])
@login_required
@instructor_only
def edit_lang(lang_id):
    lform = NewLangForm()
    lang = db.session.get(ProgramLanguage, lang_id)

    if request.method == 'POST':
        if lform.validate_on_submit():
            lang.name = lform.name.data
            db.session.commit()
            flash(f"You have edited the {lang.name} programming language.")
            return redirect(url_for('main.view_predefined_lists'))
    else:
        if lang is not None:
            lang.name = lform.name.data
        else:
            flash("Cannot edit a nonexistant programming language!")
            return redirect(url_for('main.view_predefined_lists'))

    return render_template('new_lang.html', title='Edit Programming Language', form=lform)

@main.route('/instructor/listapplications', methods=['GET', 'POST'])
@login_required
@instructor_only
def view_student_applications():
    applications = []

    # get course sections instructor teaches
    sections = current_user.get_sections()
    for section in sections:
        # get all positions for all course sections
        positions = section.get_positions()
        for position in positions:
            # get applications for positions
            applications.extend(position.get_all_applications())

    return render_template('view_student_applications.html', applications=applications)

@main.route('/instructor/listapplications/applicant/<applicant_id>/profile', methods=['GET'])
@login_required
@instructor_only
def display_applicant_profile(applicant_id):
    student = db.session.get(Student, applicant_id)
    return render_template('display_student_profile.html',
                           title = f'Applicant Profile - {student.username}',
                           student=student)

@main.route('/instructor/listapplications/<application_id>/approve', methods=['GET','POST'])
@login_required
@instructor_only
def accept_applicant(application_id):
    app = db.session.get(Application, application_id)
    student = db.session.get(Student, app.applicant_id)

    app.assign_applicant()
    db.session.commit()

    flash(f"You have accepted the PLA {student.firstname} {student.lastname} for this position")
    return redirect(url_for('main.view_student_applications'))

@main.route('/instructor/listapplications/<application_id>/deny', methods=['GET','POST'])
@login_required
@instructor_only
def deny_applicant(application_id):
    app = db.session.get(Application, application_id)
    student = db.session.get(Student, app.applicant_id)

    app.deny_applicant()
    db.session.commit()

    flash(f"You have denied the PLA {student.firstname} {student.lastname} for this position")
    return redirect(url_for('main.view_student_applications'))

@main.route('/applications/viewmy', methods=['GET', 'POST'])
@login_required
@student_only
def view_my_applications():
    applications = db.session.scalars(sqla.select(Application).where(Application.applicant_id == current_user.id )).all()
    return render_template('view_my_applications.html', applications=applications)

@main.route('/instructor/editposition/<id>', methods = ['GET', 'POST'])
@login_required
@instructor_only
def edit_position(id):
    eform = PositionEditForm()
    position = db.session.get(Position, id)

    if request.method == 'POST':
        if eform.validate_on_submit():
            position.section = eform.section.data 
            position.plas_needed = eform.plas.data
            position.hours_per_week = eform.hours.data
            position.min_GPA = eform.gpa.data
            position.preferred_major = eform.majors.data
            #position.expected_programming_langs = eform.programming.data

            for p in position.get_langs():
                position.expected_programming_langs.remove(p)

            for p in eform.programming.data:
                position.expected_programming_langs.add(p)

            db.session.add(position)
            db.session.commit()
            flash("Your changes have been saved.")
            return redirect(url_for('main.index'))

    elif request.method == 'GET':
        eform.section.data = position.section
        eform.plas.data = position.plas_needed
        eform.hours.data = position.hours_per_week
        eform.gpa.data = position.min_GPA
        eform.majors.data = position.preferred_major
        eform.programming.data = position.get_langs()
    else:
        pass

    return render_template('edit_position.html', title='Edit Position', form=eform , position = position )

