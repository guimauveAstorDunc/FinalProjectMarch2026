from datetime import datetime
from flask_wtf import FlaskForm
from flask_login import current_user
from wtforms import FloatField, StringField, SubmitField, TextAreaField, PasswordField, BooleanField, IntegerField, SelectField
from wtforms.validators import  Length, DataRequired, Email, EqualTo, ValidationError, NumberRange
from wtforms_sqlalchemy.fields import QuerySelectField, QuerySelectMultipleField
from wtforms.widgets import ListWidget, CheckboxInput

from app import db
from app.main.models import Course, Major, PastPosition, Student, Instructor, ProgramLanguage, CourseSection
import sqlalchemy as sqla

# DeleteCourseSection
class EmptyForm(FlaskForm):
    submit = SubmitField('Submit')

class CourseForm(FlaskForm):
    coursenum   = StringField('Course Number', validators=[Length(min=3, max=6)])
    title       = StringField('Course Title' , validators=[DataRequired()])
    major       = QuerySelectField('Major',
                             query_factory = lambda : db.session.scalars(sqla.select(Major)),
                             get_label = lambda theMajor : theMajor.name,
                             allow_blank = False)
    submit      = SubmitField('Post')

class CourseSectionForm(FlaskForm):
    course  = QuerySelectField('Course',
                                query_factory = lambda : db.session.scalars(sqla.select(Course)),
                                get_label = lambda theCourse : f"{theCourse.major.name} {theCourse.coursenum} - {theCourse.title}",
                                allow_blank = False)
    section = StringField('Section', validators=[DataRequired(),Length(max = 2)])
    term    = SelectField('Term', validators=[DataRequired()], choices=[
        ('A23', 'A23'), ('B23', 'B23'),
        ('C24', 'C24'), ('D24', 'D24'), ('E24', 'E24'), ('A24', 'A24'), ('B24', 'B24'),
        ('C25', 'C25'), ('D25', 'D25'), ('E25', 'E25'), ('A25', 'A25'), ('B25', 'B25'), 
        ('C26', 'C26'), ('D26', 'D26'), ('E26', 'E26'), ('A26', 'A26'), ('B26', 'B26'), 
        ('C27', 'C27'), ('D27', 'D27'), ('E27', 'E27'), ('A27', 'A27'), ('B27', 'B27'), 
        ('C28', 'C28'), ('D28', 'D28'), ('E28', 'E28'), ('A28', 'A28'), ('B28', 'B28') ])

    submit  = SubmitField('Add Section')

    def validate_section(self, section):
        if (self.term.data is not None) and (self.section.data is not None):
            query = sqla.select(CourseSection) \
                .where(CourseSection.section == self.section.data) \
                .where(CourseSection.term == self.term.data)
            section = db.session.scalars(query).first()
            if section is not None:
                raise ValidationError("This course section already exists during this term!")

class StudentEditForm(FlaskForm):
    firstname   = StringField('First Name',validators = [DataRequired(),Length(max = 100)])
    lastname    = StringField('Last Name',validators = [DataRequired(),Length(max = 100)])
    email       = StringField('Email',validators = [DataRequired(), Email(),Length(max = 120)])
    gpa         = FloatField('Cumulative GPA',validators = [DataRequired(), NumberRange(2.0,4.0,"Must be between 2.0 and 4.0")])
    password    = PasswordField('Password', validators=[DataRequired()])
    password2   = PasswordField('Repeat Password', validators=[DataRequired(), EqualTo('password')])
    majors      = QuerySelectMultipleField('Major',
                             query_factory = lambda : db.session.scalars(sqla.select(Major).order_by(Major.name)),
                             get_label = lambda theMajor : theMajor.name,
                             widget = ListWidget(prefix_label = False),
                             option_widget = CheckboxInput())
    programming = QuerySelectMultipleField('Programing Languages',
                             query_factory = lambda : db.session.scalars(sqla.select(ProgramLanguage).order_by(ProgramLanguage.name)),
                             get_label = lambda theProgram : theProgram.name,
                             widget = ListWidget(prefix_label = False),
                             option_widget = CheckboxInput())
    
    submit      = SubmitField('Submit')
        
    def validate_email(self, email):
        query = sqla.select(Student).where(Student.email == email.data)
        student = db.session.scalars(query).first()
        if student is not None:
            if student.id != current_user.id:
                raise ValidationError('Email already exists! Please use a different Email')

class InstructorEditForm(FlaskForm):
    firstname   = StringField('First Name',validators = [DataRequired(),Length(max = 100)])
    lastname    = StringField('Last Name',validators = [DataRequired(),Length(max = 100)])
    email       = StringField('Email',validators = [DataRequired(), Email(),Length(max = 120)])
    password    = PasswordField('Password', validators=[DataRequired()])
    password2   = PasswordField('Repeat Password', validators=[DataRequired(), EqualTo('password')])
    
    submit      = SubmitField('Post')

class NewPositionForm(FlaskForm):
    section     = QuerySelectField('Section', 
                             query_factory = lambda : db.session.scalars(sqla.select(CourseSection).where(CourseSection.instructor_id == current_user.id)),
                             get_label = lambda courseSection : f"{courseSection.course.major.name} {courseSection.course.coursenum} - {courseSection.section} - {courseSection.term}",
                             allow_blank = False)
    plas        = IntegerField('PLAs Needed', validators=[DataRequired(), NumberRange(min=1, max=20)])
    hours       = IntegerField('Hours Needed Per Week', validators=[DataRequired(), NumberRange(min=1,max=30)])
    gpa         = FloatField('Minimum Needed GPA',validators = [DataRequired(), NumberRange(2.0,4.0,"Must be between 2.0 and 4.0")])
    majors      = QuerySelectField('Preferred Majors',
                             query_factory = lambda : db.session.scalars(sqla.select(Major).order_by(Major.name)),
                             get_label = lambda theMajor : theMajor.name)
    programming = QuerySelectMultipleField('Programing Languages',
                             query_factory = lambda : db.session.scalars(sqla.select(ProgramLanguage).order_by(ProgramLanguage.name)),
                             get_label = lambda theProgram : theProgram.name,
                             widget = ListWidget(prefix_label = False),
                             option_widget = CheckboxInput())
    submit      = SubmitField('Post')

class ApplyForm(FlaskForm):
    prev_grade          = SelectField('Grade Received', validators=[DataRequired()], choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('NR', 'NR')])
    instructor          = StringField('Instructor', validators=[DataRequired(), Length(min=3, max=120)])
    term                = SelectField('Term', validators=[DataRequired()], choices=[
        ('A23', 'A23'), ('B23', 'B23'),
        ('C24', 'C24'), ('D24', 'D24'), ('E24', 'E24'), ('A24', 'A24'), ('B24', 'B24'),
        ('C25', 'C25'), ('D25', 'D25'), ('E25', 'E25'), ('A25', 'A25'), ('B25', 'B25'), 
        ('C26', 'C26'), ('D26', 'D26'), ('E26', 'E26'), ('A26', 'A26'), ('B26', 'B26'), 
        ('C27', 'C27'), ('D27', 'D27'), ('E27', 'E27'), ('A27', 'A27'), ('B27', 'B27'), 
        ('C28', 'C28'), ('D28', 'D28'), ('E28', 'E28'), ('A28', 'A28'), ('B28', 'B28') ])
    submit              = SubmitField('Apply')
    
    def validate_instructor(self, instructor):
        instrStr = instructor.data
        if ' ' not in instrStr[1:len(instrStr)-1]:
            raise ValidationError('Make sure to include both the first and last name of the instructor!')

class PastPLAForm(FlaskForm):
    instructor  = QuerySelectField('Instructor',
                    query_factory = lambda : db.session.scalars(sqla.Select(Instructor)).all(),
                    get_label = lambda theIns : theIns.firstname + " " + theIns.lastname,
                    allow_blank = False)
    course      = QuerySelectField('Course',
                    query_factory = lambda : db.session.scalars(sqla.Select(Course)).all(),
                    get_label = lambda theCourse : theCourse.get_title(),
                    allow_blank = False)
    term        = SelectField('Term', choices=[
        ('A23', 'A23'), ('B23', 'B23'),
        ('C24', 'C24'), ('D24', 'D24'), ('E24', 'E24'), ('A24', 'A24'), ('B24', 'B24'),
        ('C25', 'C25'), ('D25', 'D25'), ('E25', 'E25'), ('A25', 'A25'), ('B25', 'B25'), 
        ('C26', 'C26'), ('D26', 'D26'), ('E26', 'E26'), ('A26', 'A26'), ('B26', 'B26'), 
        ('C27', 'C27'), ('D27', 'D27'), ('E27', 'E27'), ('A27', 'A27'), ('B27', 'B27'), 
        ('C28', 'C28'), ('D28', 'D28'), ('E28', 'E28'), ('A28', 'A28'), ('B28', 'B28') ])
    submit      = SubmitField('Submit')
    
class NewCourseForm(FlaskForm):
    major       = QuerySelectField('Major',
                             query_factory = lambda : db.session.scalars(sqla.select(Major).order_by(Major.name)),
                             get_label = lambda theMajor : theMajor.name)
    coursenum   = StringField('Course Number',validators = [DataRequired()])
    title       = StringField('Course Title',validators = [DataRequired()])
    submit      = SubmitField('Submit')

    def validate_coursenum(self, coursenum):
        temp = int(coursenum.data.replace("X","0"))
        if temp < 500 or temp > 4999:
            raise ValidationError('Must be an acceptable course number')

class NewMajorForm(FlaskForm):
    name        = StringField('Abbreviated Major Designation',validators = [DataRequired()])
    department  = StringField('Department Name',validators = [DataRequired()])
    submit      = SubmitField('Submit')

class NewLangForm(FlaskForm):
    name    = StringField('Programming Language Name',validators = [DataRequired()])
    submit  = SubmitField('Submit')

class PositionEditForm(FlaskForm):
    section     = QuerySelectField('Section', 
                             query_factory = lambda : db.session.scalars(sqla.select(CourseSection).where(CourseSection.instructor_id == current_user.id)),
                             get_label = lambda courseSection : f"{courseSection.course.major.name} {courseSection.course.coursenum} - {courseSection.section}",
                             allow_blank = False)
    plas        = IntegerField('PLAs Needed',validators = [DataRequired()])
    hours       = IntegerField('Hours Needed Per Week',validators = [DataRequired()])
    gpa         = FloatField('Minimum Needed GPA',validators = [DataRequired(), NumberRange(2.0,4.0,"Must be between 2.0 and 4.0")])
    majors      = QuerySelectField('Preferred Majors',
                             query_factory = lambda : db.session.scalars(sqla.select(Major).order_by(Major.name)),
                             get_label = lambda theMajor : theMajor.name)
    programming = QuerySelectMultipleField('Programing Languages',
                             query_factory = lambda : db.session.scalars(sqla.select(ProgramLanguage).order_by(ProgramLanguage.name)),
                             get_label = lambda theProgram : theProgram.name,
                             widget = ListWidget(prefix_label = False),
                             option_widget = CheckboxInput())
    submit      = SubmitField('Post')