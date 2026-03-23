from time import time
from datetime import datetime,timezone
from typing import Optional
from app import db, login
from werkzeug.security import generate_password_hash, check_password_hash
from flask import current_app
from flask_login import UserMixin
import sqlalchemy as sqla
import sqlalchemy.orm as sqlo
import jwt

@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))

# Students to Majors
students_majors_table = db.Table(
    'students_majors_table',
    db.metadata,
    sqla.Column('student_id', sqla.Integer, sqla.ForeignKey('student.id'), primary_key=True),
    sqla.Column('major_id', sqla.Integer, sqla.ForeignKey('major.id'), primary_key=True)
)
# Students to Programming Languages
students_programs_table = db.Table(
    'students_programs_table',
    db.metadata,
    sqla.Column('student_id', sqla.Integer, sqla.ForeignKey('student.id'), primary_key=True),
    sqla.Column('programlanguage_id', sqla.Integer, sqla.ForeignKey('program_language.id'), primary_key=True)
)
# Positions to Programming Languages
positions_program_table = db.Table(
    'positions_program_table',
    db.metadata,
    sqla.Column('position_id', sqla.Integer, sqla.ForeignKey('position.id'), primary_key=True),
    sqla.Column('programlanguage_id', sqla.Integer, sqla.ForeignKey('program_language.id'), primary_key=True)
)
# Students to Positions
students_positions_table = db.Table(
    'students_positions_table',
    db.metadata,
    sqla.Column('student_id', sqla.Integer, sqla.ForeignKey('student.id'), primary_key=True),
    sqla.Column('position_id', sqla.Integer, sqla.ForeignKey('position.id'), primary_key=True)
)



class User(UserMixin, db.Model):
    id :            sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    username :      sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(64), index = True, unique = True) 
    password_hash : sqlo.Mapped[Optional[str]] = sqlo.mapped_column(sqla.String(256)) 
    firstname :     sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(100))
    lastname :      sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(100)) 
    email :         sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(120), index = True, unique = True)
    user_type :     sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(50))

    __mapper_args__ = {
    'polymorphic_identity': 'User',
    'polymorphic_on':user_type
    }

    # Methods
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash,password)
    
    def is_student(self):
        return self.user_type == 'Student'
    def is_instructor(self):
        return self.user_type == 'Instructor'

class Student(User):
    id :        sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(User.id), primary_key=True)
    wpi_id :    sqlo.Mapped[int] = sqlo.mapped_column(sqla.Integer())
    gpa :       sqlo.Mapped[float] = sqlo.mapped_column(sqla.Float())

    __mapper_args__ = {
    'polymorphic_identity': 'Student'
    }

    # Relationships
    majors_of_student :     sqlo.WriteOnlyMapped['Major'] = sqlo.relationship(
        secondary = students_majors_table,
        primaryjoin = (students_majors_table.c.student_id == id),
        back_populates = 'students_in_major')

    programs_of_student :   sqlo.WriteOnlyMapped['ProgramLanguage'] = sqlo.relationship(
        secondary = students_programs_table,
        primaryjoin = (students_programs_table.c.student_id == id),
        back_populates = 'students_in_program')
    # JESS
    past_plaships :         sqlo.WriteOnlyMapped['PastPosition'] = sqlo.relationship(back_populates="student")
    positions :             sqlo.WriteOnlyMapped['Position'] = sqlo.relationship(
        secondary = students_positions_table,
        primaryjoin = (students_positions_table.c.student_id == id),
        back_populates = 'plas')
    applications :          sqlo.WriteOnlyMapped['Application'] = sqlo.relationship(back_populates='applicant')

    # Methods
    def __repr__(self):
        return '<Student id: {} - name: {} {} - wpi_id: {}>'.format(self.id, self.firstname, self.lastname, self.wpi_id)
    
    def has_position(self):
        for application in db.session.scalars(self.applications.select()).all():
            if (application.status == 'Assigned'):
                return True
        return False
    
    # Getters
    def get_majors(self):
        query = self.majors_of_student.select()
        return db.session.scalars(query).all()
    def get_program(self):
        query = self.programs_of_student.select()
        return db.session.scalars(query).all()
    #JESS
    def get_past_plaships(self):
        query = self.past_plaships.select()
        return db.session.scalars(query).all()
    def get_applications(self):
        query = self.applications.select()
        return db.session.scalars(query).all()

class Instructor(User):
    id :        sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(User.id), primary_key=True)
    
    __mapper_args__ = {
    'polymorphic_identity': 'Instructor'
    }

    # Relationships
    sections :  sqlo.WriteOnlyMapped['CourseSection'] = sqlo.relationship(
        back_populates='instructor', passive_deletes=True)

    # Methods
    def __repr__(self):
        return '<Instructor id: {} - name: {} {}>'.format(self.id, self.firstname, self.lastname)

    # Getters
    def get_sections(self):
        query = self.sections.select()
        return db.session.scalars(query).all()
    def get_positions(self):
        position_list = []
        for section in self.get_sections():
            pq = section.positions.select()
            for position in db.session.scalars(pq).all():
                position_list.append(position)
        return position_list

class InstructorData(db.Model):
    id :                sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    firstname :         sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(100)) 
    lastname :          sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(100)) 
    email :             sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(120),index = True, unique = True)
    has_real_email :    sqlo.Mapped[bool] = sqlo.mapped_column(sqla.Boolean())

    def __repr__(self):
        return '<InstructorData {} - Name: {} {} - Email: {}>' \
            .format(self.id, self.firstname, self.lastname, self.email)
    
    def get_verify_email_token(self, expires_in=600):
        return jwt.encode(
            {'verify_email':self.id, 'exp':time()+expires_in},
            current_app.config['SECRET_KEY'], algorithm='HS256')
    @staticmethod
    def verify_email_token(token):
        try:
            id = jwt.decode(token, current_app.config['SECRET_KEY'],
                            algorithms=['HS256'])['verify_email']
        except:
            return
        return db.session.get(InstructorData, id)

class Major(db.Model):
    id :                sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    name :              sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(20))
    department :        sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(150))
    # Relationships
    courses :           sqlo.WriteOnlyMapped['Course'] = sqlo.relationship(
        back_populates= 'major', passive_deletes=True)
    positions :         sqlo.WriteOnlyMapped['Position'] = sqlo.relationship(
        back_populates= 'preferred_major', passive_deletes=True)
    students_in_major : sqlo.WriteOnlyMapped['Student'] = sqlo.relationship(
        secondary = students_majors_table,
        primaryjoin = (students_majors_table.c.major_id == id),
        passive_deletes = True,
        back_populates = 'majors_of_student')

    # Methods
    def __repr__(self):
        return '<Major id: {} - name: {} - department: {}>'.format(self.id,self.name,self.department)
    # Getters
    def get_name(self):
        return self.name
    def get_department(self):
        return self.department
    
    def get_courses(self):
        query = self.courses.select()
        return db.session.scalars(query).all()
    def get_students(self):
        query = self.students_in_major.select()
        return db.session.scalars(query).all()
 
class Course(db.Model):
    id :        sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    major_id :  sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Major.id),index = True)
    coursenum : sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(4), index = True)
    title :     sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(150))
    # Relationships
    major :     sqlo.Mapped['Major'] = sqlo.relationship(back_populates='courses')
    sections :  sqlo.WriteOnlyMapped['CourseSection'] = sqlo.relationship(
        back_populates='course', passive_deletes=True)

    # Methods
    def __repr__(self):
        return '<Course id: {} - coursenum: {} - title: {}>'.format(self.id,self.coursenum,self.title)

    # Getters
    def get_coursenum(self):
        return self.coursenum
    def get_title(self):
        return self.title
    def get_major(self):
        return self.major
    def get_sections(self):
        query = self.sections.select()
        return db.session.scalars(query).all()
    def get_formal_name(self):
        return f"{self.major.name} {self.coursenum} - \"{self.title}\""
    
class CourseSection(db.Model):
    id :            sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    section :       sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(2), index=True)
    term :          sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(3), index=True)
    course_id :     sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Course.id), index=True)
    instructor_id : sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Instructor.id), index=True)
    # Relationships
    course :        sqlo.Mapped['Course'] = sqlo.relationship(back_populates='sections')
    instructor :    sqlo.Mapped['Instructor'] = sqlo.relationship(back_populates='sections')
    positions :     sqlo.WriteOnlyMapped['Position'] = sqlo.relationship(
        back_populates='section', passive_deletes = True)

    # All Methods
    def __repr__(self):
        return '<CourseSection {} - {}>'.format(self.id, self.get_section_name())
    def add_section_to_parents(self):
        self.course.sections.add(self)
        self.instructor.sections.add(self)
    # Getters
    def get_section_name(self):
        return f"{self.course.major.name} {self.course.coursenum} - {self.section} {self.course.title} - {self.term}"

    def get_positions(self):
        query = self.positions.select()
        return db.session.scalars(query).all()

class ProgramLanguage(db.Model):
    id :    sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    name :  sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(25), index=True)

    #relationships
    students_in_program :   sqlo.WriteOnlyMapped['Student'] = sqlo.relationship(
        secondary = students_programs_table,
        primaryjoin = (students_programs_table.c.programlanguage_id == id),
        passive_deletes = True,
        back_populates = 'programs_of_student')

    positions_in_program :  sqlo.WriteOnlyMapped['Position'] = sqlo.relationship(
        secondary = positions_program_table,
        primaryjoin = (positions_program_table.c.programlanguage_id == id),
        passive_deletes = True,
        back_populates = 'expected_programming_langs')

    # All Methods
    def __repr__(self):
        return '<ProgramLanguage {} - {}>'.format(self.id, self.name)

    def get_students(self):
        query = self.students_in_program.select()
        return db.session.scalars(query).all()
    def get_positions(self):
        query = self.positions_in_program.select()
        return db.session.scalars(query).all()

# JESS
class PastPosition(db.Model):
    id :            sqlo.Mapped[int] = sqlo.mapped_column(primary_key = True)
    course_id :     sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Course.id), index=True)
    instructor_id : sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Instructor.id), index=True)
    student_id :    sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Student.id), index=True)
    term :          sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(3), index=True)
    # relationships
    student :       sqlo.Mapped['Student'] = sqlo.relationship(
        back_populates="past_plaships", passive_deletes=True)
    course :        sqlo.Mapped['Course'] = sqlo.relationship(passive_deletes=True)
    instructor :    sqlo.Mapped['Instructor'] = sqlo.relationship()

    # methods
    def __repr__(self):
        return '<PastPosition id: {} - Course: {} - Instructor: {} Student: {}>' \
            .format(self.id, self.course.get_formal_name(), self.instructor.username, self.student.username)
    
class Position(db.Model):
    id :                            sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    major_id :                      sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Major.id), index=True)
    section_id :                    sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(CourseSection.id), index=True)
    plas_needed :                   sqlo.Mapped[int] = sqlo.mapped_column(sqla.Integer(), index=True)
    hours_per_week :                sqlo.Mapped[int] = sqlo.mapped_column(sqla.Integer(), index=True)
    min_GPA :                       sqlo.Mapped[float] = sqlo.mapped_column(sqla.Float(), index=True)
    same_instructor_requirement :   sqlo.Mapped[bool] = sqlo.mapped_column(sqla.Boolean(), index=True)

    #relationships
    preferred_major :               sqlo.Mapped['Major'] = sqlo.relationship(
        back_populates='positions', passive_deletes=True)
    section :                       sqlo.Mapped['CourseSection'] = sqlo.relationship(
        back_populates='positions', passive_deletes=True)

    ''' About APPLICATIONS:
    For every section, there will only be one position object,
        which will represent all PLAships for a given section.
    When a Student applies to a Position,
        their Application is what initially links them to the Position,
    until their Application is approved,
        at which point they are added to the list of PLAs for the Position.
    '''
    applications :  sqlo.WriteOnlyMapped['Application'] = sqlo.relationship(
        back_populates='position', passive_deletes=True)
    
    expected_programming_langs :    sqlo.WriteOnlyMapped['ProgramLanguage'] = sqlo.relationship(
        secondary = positions_program_table,
        primaryjoin = (positions_program_table.c.position_id == id),
        passive_deletes = True,
        back_populates = 'positions_in_program')
    
    plas :                          sqlo.WriteOnlyMapped['Student'] = sqlo.relationship(
        secondary = students_positions_table,
        primaryjoin = (students_positions_table.c.position_id == id),
        passive_deletes = True,
        back_populates = 'positions')
    
    # Methods
    def __repr__(self):
        return "<Position {} - Course Section: {}>".format(self.id, self.section.get_section_name())
    
    def student_already_applied(self, student_id):
        application = self.get_application(student_id)
        return application is not None
    # Getters
    def get_all_applications(self):
        query = self.applications.select()
        return db.session.scalars(query).all()
    def get_langs(self):
        query = self.expected_programming_langs.select()
        return db.session.scalars(query).all()
    def get_plas(self):
        query = self.plas.select()
        return db.session.scalars(query).all()
    # Application Query given Known Student
    def get_application(self, student_id):
        query = sqla.select(Application) \
            .where(Application.position_id == self.id) \
            .where(Application.applicant_id == student_id)
        return db.session.scalars(query).first()
    def get_pla(self, student_id):
        query = self.plas.select().where(Student.id == student_id)
        return db.session.scalars(query).first()
    def not_full(self):
        query = self.applications.select().where(Application.status == "Assigned")
        return len(db.session.scalars(query).all()) < self.plas_needed

class Application(db.Model):
    id :                sqlo.Mapped[int] = sqlo.mapped_column(primary_key=True)
    status :            sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(8), index=True)
    applicant_id :      sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Student.id), index=True)
    position_id :       sqlo.Mapped[int] = sqlo.mapped_column(sqla.ForeignKey(Position.id), index=True)
    # Student-Provided Information when They Took the Class.
    prev_grade :        sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(2), index=True)
    prev_instructor :   sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(120), index=True)
    term_enrolled :     sqlo.Mapped[str] = sqlo.mapped_column(sqla.String(3), index=True)
    served_as_pla :     sqlo.Mapped[bool] = sqlo.mapped_column(sqla.Boolean(), index=True)
    served_term :       sqlo.Mapped[Optional[str]] = sqlo.mapped_column(sqla.String(3))
    # Relationships
    applicant :         sqlo.Mapped['Student'] = sqlo.relationship(
        back_populates='applications', passive_deletes=True)
    position :          sqlo.Mapped['Position'] = sqlo.relationship(
        back_populates='applications', passive_deletes=True)
    
    # All Methods
    def __repr__(self):
        literal_position = db.session.get(Position, self.position_id)
        return '<Application {} - Applicant: {} - Section: {}>' \
            .format(self.id, self.applicant.username, literal_position.section.get_section_name())

    def get_section_info(self):
        course = self.position.section.course
        return f"{course.major.name} {course.coursenum} - {self.position.section.section} {course.title}"

    def get_section_term(self):
        return f"{self.position.section.term}"
    # Application Approval/Denial
    def assign_applicant(self):
        self.status = 'Assigned'
        self.position.plas.add(self.applicant)
        db.session.commit()
    def deny_applicant(self):
        self.status = 'Denied'
        if self.applicant in self.position.get_plas():
            self.position.plas.remove(self.applicant)
        db.session.commit()
    def applicant_assigned(self):
        return self.status == 'Assigned'
    def applicant_denied(self):
        return self.status == 'Denied'
