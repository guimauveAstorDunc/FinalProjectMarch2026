from app.auth.auth_routes import activate_instructor_acc
from app import create_app, db
from app.main.models import CourseSection, Instructor, Major, Position, ProgramLanguage, InstructorData, Course
from config  import Config

import sqlalchemy as sqla
import sqlalchemy.orm as sqlo
import os
#os.remove("student.db")

app = create_app(Config)

app.app_context().push()

query = sqla.select(Major)
if db.session.scalars(query).first() is None:
    majors = [{'name':'CS','department':'Computer Science'},
        {'name':'DS','department':'Computer Science'},
        {'name':'RBE','department':'Robotics Engineering'},
        {'name':'ME','department':'Mechanical Engineering'}, 
        {'name':'MATH','department': 'Mathematics'},
        {'name':'WR','department': 'Writing'}  ]
    for m in majors:
        db.session.add(Major(name = m['name'],department = m['department'] ))
    db.session.commit()

query = sqla.select(ProgramLanguage)
if db.session.scalars(query).first() is None:
    programs = [{'name':'Python'},
        {'name':'Java'},
        {'name':'C++'},
        {'name':'JavaScript'}, 
        {'name':'C#'},
        {'name':'HTML'}  ]
    for p in programs:
        db.session.add(ProgramLanguage(name = p['name']))
    db.session.commit()

query = sqla.select(InstructorData)
if db.session.scalars(query).first() is None:
    instructors = [
        {'firstname':'Greg', 'lastname':'Bleb Sr.', 'email':'gregbleb2319@gmail.com', 'has_real_email':True},
        {'firstname':'John',      'lastname':'Smith',     'email':'jsmith@wpi.edu',       'has_real_email':False},
        {'firstname':'Sally',     'lastname':'Jones',     'email':'sjones@wpi.edu',       'has_real_email':False},
        {'firstname':'George',    'lastname':'Fletcher',  'email':'gfletcher@wpi.edu',    'has_real_email':False},
        {'firstname':'Jane',      'lastname':'Johnson',   'email':'jjohnson@wpi.edu',     'has_real_email':False},
        {'firstname':'Miguel',    'lastname':'Swanson',   'email':'mswanson@wpi.edu',     'has_real_email':False} ]
    for i in instructors:
        db.session.add(InstructorData(firstname = i['firstname'],
                                        lastname = i['lastname'],
                                        email = i['email'],
                                        has_real_email = i['has_real_email']))
    db.session.commit()
    activate_instructor_acc(db.session.get(InstructorData,3), 'sjones', '123')
    db.session.commit()

query = sqla.select(Course)
if db.session.scalars(query).first() is None:
    instructors = [{'major_id':'1','coursenum':'3431','title':'Databases'},
        {'major_id':'3','coursenum':'1001','title':'Introduction to Robotics'},
        {'major_id':'4','coursenum':'3411','title':'Intermediate Fluid Mechanics'},
        {'major_id':'1','coursenum':'2011','title':'Introduction to Machine Code and Assembly Language'},
        {'major_id':'5','coursenum':'2071','title':'Matrices and Linear Algebra I'},
        {'major_id':'5','coursenum':'2022','title':'Discrete Mathematics'},
        {'major_id':'6','coursenum':'1010','title':'Elements of Writing'}  ]
    for i in instructors:
        db.session.add(Course(major_id = i['major_id'],coursenum = i['coursenum'],title = i['title'] ))
    db.session.commit()

query = sqla.select(CourseSection)
if db.session.scalars(query).first() is None:
    discMath = db.session.get(Course,6); linAlg = db.session.get(Course,5)
    the_sjones = db.session.get(Instructor,1)
    section_data = [{'section':'01', 'term':'B25', 'course_id':6, 'instructor_id':1, 'course':discMath, 'instructor':the_sjones},
        {'section':'01', 'term':'C26', 'course_id':5, 'instructor_id':1, 'course':linAlg, 'instructor':the_sjones}    ]
    for s in section_data:
        section = CourseSection(section = s['section'],
                                term = s['term'],
                                course_id = s['course_id'],
                                instructor_id = s['instructor_id'],
                                course = s['course'],
                                instructor = s['instructor'])
        db.session.add(section)
        section.add_section_to_parents()
        db.session.commit()
if (db.session.get(CourseSection,1) is not None) and (db.session.get(Position,1) is None):
    discMath = db.session.get(CourseSection,1); linAlg = db.session.get(CourseSection,2)
    the_sjones = db.session.get(Instructor,1)
    position_data = [{'section':discMath, 'plas':2, 'hours':5, 'gpa':3.50, 'major':db.session.get(Major,5), 'same_instr':False, 'section_id':discMath.id, 'langs':[]},
        {'section':linAlg, 'plas':2, 'hours':10, 'gpa':3.00, 'major':db.session.get(Major,5), 'same_instr':False, 'section_id':linAlg.id, 'langs':[db.session.get(ProgramLanguage,1)]}    ]
    for p in position_data:
        position = Position(section = p['section'],
                            plas_needed = p['plas'],
                            hours_per_week = p['hours'],
                            min_GPA = p['gpa'],
                            preferred_major = p['major'],
                            same_instructor_requirement = p['same_instr'],
                            section_id = p['section_id'],)
        for lang in p['langs']:
            position.expected_programming_langs.add(lang)
        db.session.add(position)
        db.session.commit()