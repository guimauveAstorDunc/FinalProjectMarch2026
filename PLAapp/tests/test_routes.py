"""
This file contains the functional tests for the routes.
These tests use GETs and POSTs to different URLs to check for the proper behavior.
Resources:
    https://flask.palletsprojects.com/en/1.1.x/testing/ 
    https://www.patricksoftwareblog.com/testing-a-flask-application-using-pytest/ 

    Run Command:
pytest -v tests/test_routes.py
"""
import os
import pytest
from flask import  url_for,g
from app import create_app, db
from app.main.models import Instructor, InstructorData, Student, Major, Course, CourseSection, ProgramLanguage, Position, PastPosition, Application, students_majors_table, students_programs_table
from app.main.routes import get_recommended_positions
from config import Config
import sqlalchemy as sqla
from flask_login import current_user

class TestConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'sqlite://'
    SECRET_KEY = 'bad-bad-key'
    WTF_CSRF_ENABLED = False
    DEBUG = True
    TESTING = True

@pytest.fixture()
def test_client():
    # create the flask application ; configure the app for tests
    flask_app = create_app(config_class=TestConfig)
    # db.init_app(flask_app)
    # Flask provides a way to test your application by exposing the Werkzeug test Client
    # and handling the context locals for you.
    testing_client = flask_app.test_client()
    
    # Establish an application context before running the tests.
    ctx = flask_app.test_request_context()
    ctx.push()
    
    yield  testing_client 
    # this is where the testing happens!
 
    ctx.pop()


# @pytest.fixture
# def user_fixture():
#     return new_user(username='sakire', email='sakire@wpi.edu',firstname='Sakire',lastname='Arslan Ay', address='Northborough, MA')

@pytest.fixture
def init_database(request,test_client):
    # Create the database and the database table
    db.create_all()
    # initialize the majors
    if Major.query.count() == 0:
        majors = [{'name':'CS','department':'Computer Science'},{'name':'SE','department':'Systems Engineering'},{'name':'EE','department':'Electrical Engineering'},
                  {'name':'ME','department':'Mechanical Engineering'}, {'name':'MATH','department': 'Mathematics'}, {'name':'WRIT','department': 'Writing'}  ]
        for t in majors:
            db.session.add(Major(name=t['name'],department=t['department']))
        db.session.commit()


    query = sqla.select(InstructorData)
    if db.session.scalars(query).first() is None:
        instructors = [{'firstname':'John','lastname':'Smith','email':'jsmith@wpi.edu','has_real_email':False},
        {'firstname':'Sally','lastname':'Jones','email':'sjones@wpi.edu','has_real_email':False},
        {'firstname':'George','lastname':'Fletcher','email':'gfletcher@wpi.edu','has_real_email':False},
        {'firstname':'Jane','lastname':'Johnson','email':'jjohnson@wpi.edu','has_real_email':False},
        {'firstname':'Miguel','lastname':'Swanson','email':'mswanson@wpi.edu','has_real_email':False}  ]
        for i in instructors:
            db.session.add(InstructorData(firstname = i['firstname'],lastname = i['lastname'],email = i['email'],has_real_email = False))
        db.session.commit()


    query = sqla.select(Course)
    if db.session.scalars(query).first() is None:
        courses = [{'major_id':'1','coursenum':'3431','title':'Databases'},
            {'major_id':'3','coursenum':'1001','title':'Introduction to Robotics'},
            {'major_id':'4','coursenum':'3411','title':'Intermediate Fluid Mechanics'},
            {'major_id':'1','coursenum':'2011','title':'Introduction to Machine Code and Assembly Language'},
            {'major_id':'5','coursenum':'2071','title':'Matrices and Linear Algebra I'},
            {'major_id':'5','coursenum':'2022','title':'Discrete Mathematics'},
            {'major_id':'6','coursenum':'1010','title':'Elements of Writing'}  ]
        for i in courses:
            db.session.add(Course(major_id = i['major_id'],coursenum = i['coursenum'],title = i['title'] ))
        db.session.commit()
    
    # language
    lang_py = ProgramLanguage(name='Python')
    db.session.add(lang_py)
    db.session.commit()

    #add users
    s1 = Student(username='greg',
                email='greg@wpi.edu',
                firstname='Greg',lastname='Bleb',
                wpi_id= 123456789 ,
                gpa = 3.0,
                user_type = "Student")
    s1.set_password('123')

    i1 = Instructor(username='rwilliams',
                email='rwilliams@wpi.edu',
                firstname='Ryan',
                lastname='Williams',
                user_type = "Instructor")
    i1.set_password('123')
    # Insert user data
    db.session.add(s1)
    db.session.add(i1)
    db.session.commit()


    intro_robotics = db.session.scalars(sqla.select(Course).where(Course.title == 'Introduction to Robotics')).first()
    instructor = i1
    cs1 = CourseSection(section = '01',
                        term = 'D25',
                        # course_id = course.id,
                        # instructor_id = instructor.id,
                        course = intro_robotics,
                        instructor = instructor)
    db.session.add(cs1)
    db.session.commit()
    major = db.session.scalars(sqla.select(Major).where(Major.name == 'SE')).first()

    p1 = Position(section = cs1, 
                  preferred_major = major, 
                  plas_needed = 2, 
                  hours_per_week = 3, 
                  min_GPA = 2.0, 
                  same_instructor_requirement = False)
    
    db.session.add(p1)
    db.session.commit()

    yield  # this is where the testing happens!
    db.drop_all()

@pytest.fixture
def init_recommended_data():
    # ~~~ data for recommendations test ~~~ 
    db.create_all()

    # languages
    lang_py = ProgramLanguage(name='Python')
    lang_java = ProgramLanguage(name='Java')
    db.session.add(lang_py)
    db.session.add(lang_java)
    db.session.commit()

    #majors
    majors = ['CS','SE','ME']
    for m in majors:
        db.session.add(Major(name=m, department=m))
    db.session.commit()
    major_cs = db.session.scalars(sqla.select(Major).where(Major.name == 'CS')).first()
    major_me = db.session.scalars(sqla.select(Major).where(Major.name == 'ME')).first()
    major_se = db.session.scalars(sqla.select(Major).where(Major.name == 'SE')).first()

    # instructor
    instructor = Instructor(username='rwilliams', email='rwilliams@wpi.edu', firstname='Ryan', lastname='Williams', user_type='Instructor')
    instructor.set_password('123')
    db.session.add(instructor)
    db.session.commit()

    # student
    s2 = Student(username='jess', email='jess@wpi.edu',firstname='jess',lastname='signore',wpi_id=999888777, gpa=2.5,user_type="Student")
    s2.set_password('123')
    db.session.add(s2)
    db.session.flush()

    db.session.execute(
        students_majors_table.insert().values(student_id=s2.id, major_id=major_cs.id)
    )
    db.session.execute(
        students_programs_table.insert().values(student_id=s2.id, programlanguage_id=lang_py.id)
    )
    # s2.majors_of_student.append(major_cs)
    # s2.programs_of_student.append(lang_py)
    db.session.commit()
    
    # courses 
    intro_robotics = Course(title='Introduction to Robotics', major_id=major_se.id,coursenum=1001)
    soft_eng = Course(title='Databases', major_id=major_cs.id, coursenum='3431')
    fluid_mechs = Course(title='Intermediate Fluid Mechanics', major_id=major_me.id, coursenum='3411')
    
    # course sections
    cs1 = CourseSection(section = '01',term = 'D25', course = intro_robotics,instructor = instructor)
    cs2 = CourseSection(section='02',term='D25',course=soft_eng,instructor=instructor)
    cs3 = CourseSection(section='01',term='C25',course=fluid_mechs,instructor=instructor)

    # Position 1
    p1 = Position(section = cs1, preferred_major = major_se, plas_needed = 2, hours_per_week = 3, min_GPA = 2.0, same_instructor_requirement = False)
    db.session.add(p1)
    db.session.flush()
    # +1 language matches
    # +2 PLA'd this course
    # +2 PLA'd for this instructor
    # +2 PLA'd class for this major (2nd past PLAship)
    # +2 PLA'd for this instructor (2nd past PLAship)
    # SCORE = 8

    # Position 2
    p2 = Position(section=cs2, preferred_major=major_cs,plas_needed=1,hours_per_week=5,min_GPA=3.0,same_instructor_requirement=True)
    db.session.add(p2)
    db.session.flush()
    # +2 major matches
    # +1 language matches
    # +2 PLA'd for instructor
    # +2 PLA'd for this course 
    # +2 PLA'd for instructor (2nd past PLAship)
    # +1 PLA'd class for major (2nd past PLAship)
    # -1 lower GPA
    # SCORE = 9

    # Position 3
    p3 = Position(section=cs3, preferred_major=major_me,plas_needed=1,hours_per_week=4,min_GPA=2.4, same_instructor_requirement=False)
    db.session.add(p3)
    db.session.flush()
    # +2 PLA'd for instructor
    # +2 PLA'd for instructor (2nd past PLAship)
    # SCORE = 4

    # add languages to positions
    p1.expected_programming_langs.add(lang_py) #s2 knows python
    p2.expected_programming_langs.add(lang_py) #s2 knows python
    p3.expected_programming_langs.add(lang_java) #s2 doesn't know java

    # past pla app to test past course
    past_app = PastPosition(student=s2,course=intro_robotics,instructor=instructor,term='A24')
    past_app2 = PastPosition(student=s2,course=soft_eng,instructor=instructor,term='B24')
    
    # create applications
    app1 = Application(status='Pending',applicant_id=s2.id, position_id = p1.id, prev_grade = 'A', prev_instructor = 'app1', term_enrolled='B24', served_as_pla = False)
    app2 = Application(status='Pending',applicant_id=s2.id, position_id = p2.id, prev_grade = 'B', prev_instructor = 'app2', term_enrolled='A24', served_as_pla = False)
    app3 = Application(status='Pending',applicant_id=s2.id, position_id = p3.id, prev_grade = 'C', prev_instructor = 'app3', term_enrolled='B24', served_as_pla = False)

    # add/commit all
    db.session.add_all([intro_robotics, soft_eng, fluid_mechs, cs1, cs2, cs3, past_app, past_app2, app1, app2, app3])
    db.session.commit() 

    yield
    db.drop_all()


def test_activate_page(request,test_client,init_database):
    query = sqla.select(InstructorData).where(InstructorData.email == 'jsmith@wpi.edu')
    email = str(db.session.scalars(query).first().id)
    response = test_client.get('/instructor/{}/activate'.format(id))
    assert response.status_code == 200
    assert b"Activate" in response.data

def test_activate(request,test_client,init_database):
    # Create a test client using the Flask application configured for testing
    query = sqla.select(InstructorData).where(InstructorData.email == 'jsmith@wpi.edu')
    email = str(db.session.scalars(query).first().id)
    response = test_client.post('/instructor/{}/activate'.format(email), 
                          data=dict(username='jsmith', password="321",password2="321"),
                          follow_redirects = True)
    assert response.status_code == 200
    # get the data for the new user from DB
    i = db.session.scalars(sqla.select(Instructor).where(Instructor.username == 'jsmith')).first()
    i_count = db.session.scalar(sqla.select(db.func.count()).where(Instructor.username == 'jsmith'))

    assert i.lastname == 'Smith'
    assert i_count == 1
    # Assumption: The application should re-direct to login page after login. 
    assert b"Sign In" in response.data   


def test_register_page(request,test_client):
    # Create a test client using the Flask application configured for testing
    response = test_client.get('/student/register')
    assert response.status_code == 200
    assert b"Register" in response.data

def test_register(request,test_client,init_database):
    # Create a test client using the Flask application configured for testing
    response = test_client.post('/student/register', 
                          data=dict(username='john', email='john@wpi.edu', password="bad-bad-password",password2="bad-bad-password", firstname='John',lastname='Yates', wpi_id= 111111111 ,gpa = 3.0,user_type = "Student"),
                          follow_redirects = True)
    assert response.status_code == 200
    # get the data for the new user from DB
    s = db.session.scalars(sqla.select(Student).where(Student.username == 'john')).first()
    s_count = db.session.scalar(sqla.select(db.func.count()).where(Student.username == 'john'))

    assert s.lastname == 'Yates'
    assert s_count == 1
    # Assumption: The application should re-direct to login page after login. 
    assert b"Sign In" in response.data   

def test_invalidlogin(request,test_client,init_database):
    """
    GIVEN a Flask application configured for testing
    WHEN the '/login' form is submitted (POST) with wrong credentials
    THEN check that the response is valid and login is refused 
    """
    response = test_client.post('/user/login', 
                          data=dict(username='greg', password='12345',remember_me=False),
                          follow_redirects = True)
    assert response.status_code == 200
    assert b'Either Username or Password was not correct.' in response.data

# ------------------------------------
# Helper functions

def do_login(test_client, path , username, passwd):
    response = test_client.post(path, 
                          data=dict(username= username, password=passwd, remember_me=False),
                          follow_redirects = True)
    assert response.status_code == 200

def do_logout(test_client, path):
    response = test_client.get(path,                       
                          follow_redirects = True)
    assert response.status_code == 200

# ------------------------------------

def test_login_db(request,test_client,init_database):
    response = test_client.post('/user/login', 
                          data=dict(username= 'greg', password='123', remember_me=False),
                          follow_redirects = True)
    assert response.status_code == 200
    assert current_user.username == 'greg'

def test_login_logout(request,test_client,init_database):
    """
    GIVEN a Flask application configured for testing
    WHEN the '/student/login' form is submitted (POST) with correct credentials
    THEN check that the response is valid and login is succesfull 
    """
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')

    do_logout(test_client, path = '/user/logout')

def test_view_student_profile(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')
    response = test_client.get('/student/profile')
    assert response.status_code == 200
    assert b'Student Username: greg' in response.data
    assert b'greg@wpi.edu' in response.data
    do_logout(test_client, path = '/user/logout')

def test_edit_student_profile(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')
    response = test_client.post('/student/editprofile', 
                          data=dict( email='greg@wpi.edu', password="123",password2="123", firstname='Greg',lastname='Blob',gpa = 3.0, majors = ['1'], programming = []),
                          follow_redirects = True)
    user = db.session.scalars(sqla.select(Student).where(Student.username == 'greg')).first()

    assert response.status_code == 200
    assert user.lastname == 'Blob'
    assert user.gpa == 3.0
    assert b'Computer Science' in response.data

    do_logout(test_client, path = '/user/logout')

def test_edit_instructor_profile(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    response = test_client.post('/instructor/editprofile', 
                          data=dict( email='rwilliams@wpi.edu', password="123",password2="123", firstname='Ronald',lastname='William'),
                          follow_redirects = True)
    user = db.session.scalars(sqla.select(Instructor).where(Instructor.username == 'rwilliams')).first()

    assert response.status_code == 200
    assert user.firstname == 'Ronald'
    assert user.lastname == 'William'
    assert user.email == 'rwilliams@wpi.edu'
    assert b'Ronald' in response.data

    do_logout(test_client, path = '/user/logout')

def test_view_instructor_profile(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    assert current_user.user_type == 'Instructor'
    response = test_client.get('/instructor/profile',follow_redirects = True)

    assert response.status_code == 200
    assert b'Instructor username: rwilliams' in response.data
    assert b'rwilliams@wpi.edu' in response.data
    do_logout(test_client, path = '/user/logout')


def test_create_section(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    course = str(db.session.scalars(sqla.select(Course).where(Course.title == 'Databases')).first().id)
    response = test_client.post('/instructor/addsection',data=dict(section = '01',
        term = 'C25',
        course = course
        ),follow_redirects = True)
        
    assert response.status_code == 200
    assert b'Databases' in response.data

    section = db.session.scalars(
        sqla.select(CourseSection).where(CourseSection.section == '01', CourseSection.term == 'C25')
    ).first()
    assert section is not None

    do_logout(test_client, path = '/user/logout')

def test_remove_section(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    section = db.session.scalars(sqla.select(CourseSection)).first()

    response = test_client.post('/instructor/section/{}/remove'.format(section.id),follow_redirects=True)
    assert response.status_code == 200

    section = db.session.get(CourseSection, section.id)
    assert section is None

    do_logout(test_client, path = '/user/logout')

def test_create_position(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    majors = str(db.session.scalars(sqla.select(Major)).first().id)
    section = str(db.session.scalars(sqla.select(CourseSection).where(CourseSection.term == 'D25')).first().id)
    response = test_client.post('/instructor/addposition',data=dict(section = section,
        plas = 2,
        hours = 3,
        gpa = 3.5,
        majors = majors,


        ),follow_redirects = True)
    
    assert response.status_code == 200
    assert b'3.5' in response.data
    assert b'Introduction to Robotics' in response.data

    position = db.session.scalars(
        sqla.select(Position).where(Position.min_GPA == 3.5)
    ).first()
    assert position is not None
    assert position.hours_per_week == 3

    do_logout(test_client, path = '/user/logout')

def test_edit_position(request,test_client,init_recommended_data):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    position = db.session.scalars(sqla.select(Position)).first()
    original_gpa = position.min_GPA
    original_hours = position.hours_per_week

    new_section = db.session.scalars(sqla.select(CourseSection).where(CourseSection.section != position.section.section)).first()
    new_major = db.session.scalars(sqla.select(Major).where(Major.id != position.preferred_major.id)).first()

    lang = db.session.scalars(sqla.select(ProgramLanguage)).first()

    response = test_client.post('/instructor/editposition/{}'.format(position.id),
    data=dict(section=new_section.id,plas=6,hours=8,gpa=3.8,majors=new_major.id,programming=[lang.id]),
    follow_redirects=True)

    position = db.session.get(Position, position.id)
    assert response.status_code == 200

    assert b"Your changes have been saved." in response.data

    assert position.section.id == new_section.id
    assert position.plas_needed == 6
    assert position.hours_per_week == 8
    assert position.min_GPA == 3.8
    assert position.preferred_major.id == new_major.id

    assert lang.id == position.get_langs()[0].id

    do_logout(test_client, path='/user/logout')

def test_add_past_position(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')

    course = db.session.scalars(sqla.select(Course).where(Course.title == 'Databases')).first()

    instructor = db.session.scalars(sqla.select(Instructor).where(Instructor.username == 'rwilliams')).first()

    response = test_client.post(
        '/student/addpastposition',
        data=dict(course=course.id, instructor=instructor.id, term='B24'),
        follow_redirects=True
    )
    assert response.status_code == 200

    past = db.session.scalars(sqla.select(PastPosition).where(PastPosition.course_id == course.id)).first()
    assert past is not None
    assert past.term == 'B24'
    assert b'Databases' in response.data

    do_logout(test_client, path = '/user/logout')

def test_remove_past_position(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')

    course = db.session.scalars(sqla.select(Course).where(Course.title == 'Databases')).first()

    instructor = db.session.scalars(sqla.select(Instructor).where(Instructor.username == 'rwilliams')).first()

    pastpos = PastPosition(student=current_user, course=course, instructor=instructor, term='A24')
    db.session.add(pastpos)
    db.session.commit()

    response = test_client.post('/student/pastposition/{}/remove'.format(pastpos.id), follow_redirects = True)
    assert response.status_code == 200

    pastpos = db.session.get(PastPosition, pastpos.id)
    assert pastpos is None

    do_logout(test_client, path = '/user/logout')

def test_plaship_details(request, test_client, init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')
    position = db.session.scalars(sqla.select(Position)).first()

    response = test_client.get('/student/positiondetails/{}'.format(position.id),follow_redirects=True)
    assert response.status_code == 200

    assert position.section.course.title.encode() in response.data
    #assert str(position.min_GPA).encode() in response.data
    #print("\n\n~~~ DEBUG \n" + response.data.decode() + "\n\n~~~~~~~~~~~~~~~~~~~~")
    #assert b'GPA' in response.data
    assert b'Introduction to Robotics' in response.data
    assert b'Apply' in response.data

    do_logout(test_client, path = '/user/logout')


def test_view_predef_lists(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    response = test_client.get('/instructor/predefinedlists')
    
    assert response.status_code == 200
    assert b'Course Catalog' in response.data

    do_logout(test_client, path = '/user/logout')

def test_add_course(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    major = db.session.scalars(sqla.select(Major)).first()

    response = test_client.post('/course/create',data=dict(title='Algorithms', coursenum='2223', major=major.id),follow_redirects=True)
    assert response.status_code == 200

    course = db.session.scalars(sqla.select(Course).where(Course.title == 'Algorithms')).first()
    assert course is not None
    assert b'Algorithms' in response.data

    do_logout(test_client, path = '/user/logout')

def test_remove_course(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    course = db.session.scalars(sqla.select(Course).where(Course.title == 'Elements of Writing')).first()
    '/course/<course_id>/remove'
    response = test_client.post('/course/{}/remove'.format(course.id),follow_redirects = True)
    c = db.session.scalars(sqla.select(Course).where(Course.title == 'Elements of Writing')).first()
    c_count = db.session.scalar(sqla.select(db.func.count()).where(Course.title == 'Elements of Writing'))

    assert response.status_code == 200
    assert c == None
    assert c_count == 0
    assert not (b'1010 - Elements of Writing' in response.data)
    do_logout(test_client, path = '/user/logout')

def test_edit_course(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    course = db.session.scalars(sqla.select(Course)).first()

    major_id = db.session.scalars(sqla.select(Major).where(Major.name == "CS")).first().id

    response = test_client.post('/course/{}/edit'.format(course.id), data=dict(title='Advanced Soft Eng', coursenum='4733',major=major_id,submit=True), follow_redirects=True)
    assert response.status_code == 200

    course = db.session.get(Course, course.id)
    assert course.title == 'Advanced Soft Eng'
    assert course.major.id == major_id
    assert course.coursenum == '4733'
    assert b'Advanced Soft Eng' in response.data

    do_logout(test_client, path = '/user/logout')

def test_add_major(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    response = test_client.post('/major/create', data=dict(name='testmajor',department='TE'),follow_redirects=True)
    assert response.status_code == 200

    major = db.session.scalars(sqla.select(Major).where(Major.name == 'testmajor')).first()
    assert major is not None
    assert b'testmajor' in response.data
    assert b'TE' in response.data

    do_logout(test_client, path = '/user/logout')


def test_remove_major(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    major = db.session.scalars(sqla.select(Major).where(Major.name == 'SE')).first()
    response = test_client.post('/major/{}/remove'.format(major.id),follow_redirects = True)
    m = db.session.scalars(sqla.select(Major).where(Major.name == 'SE')).first()
    m_count = db.session.scalar(sqla.select(db.func.count()).where(Major.name == 'SE'))

    assert response.status_code == 200
    assert m == None
    assert m_count == 0
    assert not (b'SE' in response.data)
    do_logout(test_client, path = '/user/logout')

def test_edit_major(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    major = db.session.scalars(sqla.select(Major).where(Major.name == 'SE')).first()
    response = test_client.post('/major/{}/edit'.format(major.id),data=dict(name='editmajor',department='EM'),follow_redirects = True)
    assert response.status_code == 200

    major = db.session.get(Major, major.id)
    assert major.name == 'editmajor'
    assert major.department == 'EM'
    assert b'editmajor' in response.data

    do_logout(test_client, path = '/user/logout')

def test_add_lang(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    response = test_client.post('/programlanguage/create',data=dict(name = 'ArnoldC'),follow_redirects = True)
    l = db.session.scalars(sqla.select(ProgramLanguage).where(ProgramLanguage.name == 'ArnoldC')).first()
    lcount = db.session.scalar(sqla.select(db.func.count()).where(ProgramLanguage.name == 'ArnoldC'))

    assert response.status_code == 200
    assert b'ArnoldC' in response.data
    assert l.name == 'ArnoldC'
    assert lcount == 1
    do_logout(test_client, path = '/user/logout')

def test_remove_language(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    lang = db.session.scalars(sqla.select(ProgramLanguage).where(ProgramLanguage.name == 'Python')).first()

    response = test_client.post('/programlanguage/{}/remove'.format(lang.id),follow_redirects=True)
    assert response.status_code == 200

    lang = db.session.get(ProgramLanguage, lang.id)
    assert lang is None

    do_logout(test_client, path = '/user/logout')

def test_edit_lang(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')
    lang = db.session.scalars(sqla.select(ProgramLanguage).where(ProgramLanguage.name == 'Python')).first()

    response = test_client.post('/programlanguage/{}/edit'.format(lang.id),data=dict(name = 'ArnoldC'),follow_redirects = True)
    assert response.status_code == 200

    assert b'ArnoldC' in response.data

    do_logout(test_client, path = '/user/logout')


def test_view_apply(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')
    p = db.session.scalars(sqla.select(Position).where(Position.min_GPA == 2.0)).first()
    response = test_client.get('/student/position/{}/apply'.format(p.id),follow_redirects = True)

    assert response.status_code == 200
    assert b'Apply to' in response.data
    assert b'When you took this class previously, what grade did you receive?' in response.data

    do_logout(test_client, path = '/user/logout')

def test_apply(request,test_client,init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')
    p = db.session.scalars(sqla.select(Position).where(Position.min_GPA == 2.0)).first()
    response = test_client.post('/student/position/{}/apply'.format(p.id),data=dict(prev_grade = 'A', term = 'C25', instructor = 'John Smith'),follow_redirects = True)

    a = db.session.scalars(sqla.select(Application).where(Application.prev_grade == 'A')).first()
    acount = db.session.scalar(sqla.select(db.func.count()).where(Application.prev_grade == 'A'))
    assert response.status_code == 200
    assert acount == 1
    assert a.applicant_id == current_user.id
    assert a.status == 'Pending'

    student = db.session.scalars(
        sqla.select(Student).where(Student.username == 'greg')
    ).first()
    assert a.applicant_id == student.id
    

    do_logout(test_client, path = '/user/logout')

def test_withdraw(request, test_client, init_database):
    do_login(test_client, path = '/user/login', username = 'greg', passwd = '123')

    p = db.session.scalars(sqla.select(Position).where(Position.min_GPA == 2.0)).first()

    response_apply = test_client.post('/student/position/{}/apply'.format(p.id),data=dict(prev_grade = 'A', term = 'C25', instructor = 'John Smith', submit=True),follow_redirects = True)
    assert response_apply.status_code == 200

    app = db.session.scalars(
        sqla.select(Application).where(Application.position_id == p.id)
    ).first()
    assert app is not None

    response = test_client.post('/student/position/{}/withdraw'.format(p.id), follow_redirects=True)
    assert response.status_code == 200

    acount = db.session.scalar(sqla.select(db.func.count()).where(Application.position_id == p.id))
    assert acount == 0

    do_logout(test_client, path = '/user/logout')

def test_recommended(request,test_client,init_recommended_data):
    do_login(test_client, path="/user/login",username='jess',passwd='123')
    positions = db.session.scalars(sqla.select(Position)).all()

    rankings, other_positions = get_recommended_positions(positions)
    titles = [t[1].section.course.title for t in rankings]
    scores = [t[0] for t in rankings]
    
    assert scores == [9, 8, 4]
    assert titles == ['Databases', 'Introduction to Robotics', 'Intermediate Fluid Mechanics']
    do_logout(test_client, path = '/user/logout')

def test_view_my_applications(request,test_client,init_recommended_data):
    do_login(test_client, path="/user/login",username='jess',passwd='123')

    response = test_client.get('/applications/viewmy',follow_redirects=True)
    assert response.status_code == 200

    assert b'My Applications' in response.data
    assert b'app1' in response.data
    assert b'app2' in response.data
    assert b'app3' in response.data
    assert b'A24' in response.data
    assert b'B24' in response.data
    assert b'Pending' in response.data

    do_logout(test_client, '/user/logout')

def test_view_student_applications(request,test_client,init_recommended_data):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    response = test_client.get('/instructor/listapplications', follow_redirects=True)
    
    assert response.status_code == 200
    assert b'Applications' in response.data
    assert b'app1' in response.data
    assert b'app2' in response.data
    assert b'app3' in response.data

    do_logout(test_client, path = '/user/logout')

def test_display_applicant_profile(request,test_client,init_recommended_data):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    student = db.session.scalars(sqla.select(Student)).first()

    # no longer use /applicant/{}/profile route - just javascript toggle button
    response = test_client.get('/instructor/listapplications', follow_redirects=True)

    assert b'Student Username:' in response.data
    assert b'jess signore' in response.data
    assert b'Cumulative GPA:' in response.data
    assert student.username.encode() in response.data
    assert student.email.encode() in response.data

    do_logout(test_client, path = '/user/logout')

def test_accept_applicant(request,test_client,init_recommended_data):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    app = db.session.scalars(sqla.select(Application)).first()

    response = test_client.post('/instructor/listapplications/{}/approve'.format(app.id),follow_redirects=True)
    assert response.status_code == 200

    app = db.session.get(Application, app.id)
    assert app.status == 'Assigned'
    assert b'Assigned' in response.data

    do_logout(test_client, '/user/logout')

def test_deny_applicant(request,test_client,init_recommended_data):
    do_login(test_client, path = '/user/login', username = 'rwilliams', passwd = '123')

    app = db.session.scalars(sqla.select(Application)).first()

    response = test_client.post('/instructor/listapplications/{}/deny'.format(app.id),follow_redirects=True)
    assert response.status_code == 200

    app = db.session.get(Application, app.id)
    assert app.status == 'Denied'
    assert b'Denied' in response.data

    do_logout(test_client, '/user/logout')