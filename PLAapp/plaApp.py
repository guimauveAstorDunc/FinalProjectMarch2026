from app import db, create_app
from config import Config
from app.main.models import Course, Major, Student, InstructorData, ProgramLanguage
import sqlalchemy as sqla
import sqlalchemy.orm as sqlo
from flask_login import current_user
from auth import auth0
from datetime import datetime, timezone

from flask import request, g
from dotenv import load_dotenv
import os

app = create_app(Config)
app.secret_key = os.getenv('AUTH0_SECRET')

# Configure session for Auth0
app.config.update(
    SESSION_COOKIE_SECURE=False,  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
)

@app.before_request
def store_request_response():
    """Make request/response available for Auth0 SDK"""
    g.store_options = {"request": request}

@app.shell_context_processor
def make_shell_context():
    return {'sqla': sqla, 'sqlo': sqlo, 'db': db, 'Course': Course , 'Major': Major, 'Student' : Student}


@sqla.event.listens_for(Major.__table__,'after_create')
def add_majors(*args, **kwargs):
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

@sqla.event.listens_for(ProgramLanguage.__table__,'after_create')
def add_programs(*args, **kwargs):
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

@sqla.event.listens_for(InstructorData.__table__,'after_create')
def add_instructorData(*args, **kwargs):
    query = sqla.select(InstructorData)
    if db.session.scalars(query).first() is None:
        instructors = [
            {'firstname':'Greg', 'lastname':'Bleb Sr.', 'email':'gregbleb2319@gmail.com', 'has_real_email':True},
            {'firstname':'John', 'lastname':'Smith', 'email':'jsmith@wpi.edu', 'has_real_email':False},
            {'firstname':'Sally', 'lastname':'Jones', 'email':'sjones@wpi.edu', 'has_real_email':False},
            {'firstname':'George', 'lastname':'Fletcher', 'email':'gfletcher@wpi.edu', 'has_real_email':False},
            {'firstname':'Jane', 'lastname':'Johnson', 'email':'jjohnson@wpi.edu', 'has_real_email':False},
            {'firstname':'Miguel', 'lastname':'Swanson', 'email':'mswanson@wpi.edu', 'has_real_email':False} ]
        for i in instructors:
            db.session.add(InstructorData(firstname = i['firstname'],
                                          lastname = i['lastname'],
                                          email = i['email'],
                                          has_real_email = i['has_real_email']))
        db.session.commit()

@sqla.event.listens_for(Course.__table__,'after_create')
def add_courses(*args, **kwargs):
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

@app.before_request
def initDB(*args, **kwargs):
    if app._got_first_request:
        db.create_all()


if __name__ == "__main__":
    app.run(debug=True, port=3000)

