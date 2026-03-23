from flask_wtf import FlaskForm
from flask_login import current_user
from wtforms import StringField, SubmitField, TextAreaField, PasswordField, BooleanField, IntegerField, FloatField
from wtforms.validators import  Length, DataRequired, Email, EqualTo, ValidationError, NumberRange
from wtforms_sqlalchemy.fields import QuerySelectField, QuerySelectMultipleField

from app import db
from app.main.models import Student, Instructor, InstructorData, User
import sqlalchemy as sqla

def get_idata():
    return db.session.scalars(sqla.select(InstructorData))

def get_idatalabel(theIdat):
    return theIdat.email

# Template Form for any Single-Click Actions
# likely including Student Applications.
class EmptyForm(FlaskForm):
    submit = SubmitField('Submit')

class RegisterForm(FlaskForm):
    username    = StringField('Username',validators = [DataRequired()])
    firstname   = StringField('First Name',validators = [DataRequired()])
    lastname    = StringField('Last Name',validators = [DataRequired()])
    email       = StringField('Email',validators = [DataRequired(), Email()])
    wpi_id      = IntegerField('WPI ID',validators = [DataRequired(),NumberRange(100000000,999999999,"Must be 9 Digits")])
    gpa         = FloatField('GPA',validators = [DataRequired(),NumberRange(2.0,4.0,"Must be between 2.0 and 4.0")])
    password    = PasswordField('Password', validators=[DataRequired()])
    password2   = PasswordField('Repeat Password', validators=[DataRequired(), EqualTo('password')])

    submit      = SubmitField('Register')

    def validate_username(self, username):
        query = sqla.select(User).where(User.username == username.data)
        user = db.session.scalars(query).first()
        if user is not None:
            raise ValidationError('Username already exists! Please use a different Username')
        
    def validate_email(self, email):
        query = sqla.select(User).where(User.email == email.data)
        user = db.session.scalars(query).first()
        if user is not None:
            raise ValidationError('Email already exists! Please use a different Email')

# TODO
class LoginForm(FlaskForm):
    username    = StringField('Username', validators=[DataRequired()])
    password    = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember me')
    
    submit      = SubmitField('Sign in')

class ConfirmEmailForm(FlaskForm):
    email       = QuerySelectField('Email',
                             query_factory = get_idata,
                             get_label = get_idatalabel,
                             allow_blank = False)
    submit      = SubmitField('Confirm Email')

class ActivateForm(FlaskForm):
    username    = StringField('Username',validators = [DataRequired()])
    password    = PasswordField('Password', validators=[DataRequired()])
    password2   = PasswordField('Repeat Password', validators=[DataRequired(), EqualTo('password')])

    submit      = SubmitField('Activate')
