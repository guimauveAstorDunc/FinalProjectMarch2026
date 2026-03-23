from app import db, mail
from app.auth import auth_blueprint as auth
from app.auth.auth_forms import  RegisterForm, LoginForm, ConfirmEmailForm, ActivateForm
from app.auth.email import send_verification_email
from app.main.models import  Student, User, Instructor, InstructorData
from flask import render_template, flash, redirect, url_for, g, request
from flask_login import login_user, current_user, logout_user, login_required
from flask_mail import Message
from auth import auth0
import sqlalchemy as sqla

# Instr Account Activation Helper Function
def activate_instructor_acc(instructor_data, username, password):
    instructor = Instructor(username = username,
                          firstname = instructor_data.firstname,
                          lastname = instructor_data.lastname,
                          email = instructor_data.email,
                          user_type = "Instructor")
    instructor.set_password(password)
    db.session.add(instructor)
    db.session.delete(instructor_data)
    db.session.commit()

@auth.route('/student/register', methods = ['GET','POST'])
def register():
    rform = RegisterForm()
    if rform.validate_on_submit():
        student = Student(username = rform.username.data,
                           firstname = rform.firstname.data,
                          lastname = rform.lastname.data,
                          email = rform.email.data,
                          wpi_id = rform.wpi_id.data,
                          gpa = rform.gpa.data,
                          user_type = "Student"
                          )
        student.set_password(rform.password.data)
        db.session.add(student)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for("auth.login"))
    return render_template('register.html', form=rform, title="Register")

@auth.route('/instructor/confirm_email', methods = ['GET', 'POST'])
def confirm_email():
    ceform = ConfirmEmailForm()
    if ceform.validate_on_submit():
        query = sqla.select(InstructorData).where(InstructorData.email == ceform.email.data.email)
        olddata = db.session.scalars(query).first()
        if olddata.has_real_email:
            send_verification_email(olddata)
            flash("Check your email for further instructions to activate your account.")
            return redirect(url_for('auth.login'))
        return redirect(url_for('auth.activate', instrdata_id=olddata.id))
    return render_template('confirm_email.html', title="Confirm Email", form=ceform)

@auth.route('/instructor/<instrdata_id>/activate', methods = ['GET','POST'])
def activate(instrdata_id):
    instructor_data = db.session.get(InstructorData, instrdata_id)
    aform = ActivateForm()
    if aform.validate_on_submit():
        activate_instructor_acc(instructor_data, aform.username.data, aform.password.data)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for("auth.login"))
    return render_template('activate.html', form=aform)

@auth.route('/verify_email/<token>', methods=['GET', 'POST'])
def verify_email(token):
    instr = InstructorData.verify_email_token(token)
    if not instr:
        return redirect(url_for('auth.login'))
    flash("Create a username and password to complete your account activation.")
    return redirect(url_for("auth.activate", instrdata_id=instr.id))

@auth.route('/user/login', methods = ['GET','POST'])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("main.index"))
    lform = LoginForm()

    if lform.validate_on_submit():
        query = sqla.select(User).where(User.username == lform.username.data)
        user = db.session.scalars(query).first()
        if (user is None) or (user.check_password(lform.password.data) == False):
            flash('Either Username or Password was not correct.')
            return redirect(url_for('auth.login'))

        login_user(user, remember=lform.remember_me.data)
        flash('The user {} has successfully logged in!'.format(current_user.username))
        return redirect(url_for("main.index"))

    return render_template('login.html', form=lform, title="Sign In - PLA Recruiter")

@auth.route('/user/logout', methods = ['GET'])
@login_required
async def logout():
    logout_user()
    if(g.__contains__('store_options')):
        auser = await auth0.get_user(g.store_options)
        if(auser is not None):
            logout_url = await auth0.logout(None,g.store_options)
            return redirect(logout_url)
    flash("The user has successfully been logged out.")
    return redirect(url_for('auth.login'))


@auth.route('/authorize')
async def ssologin():
    authorization_url = await auth0.start_interactive_login({}, g.store_options)
    return redirect(authorization_url)

@auth.route('/callback')
async def callback():
    """Handle Auth0 callback after login"""
    try:
        result = await auth0.complete_interactive_login(str(request.url), g.store_options)
        auser = await auth0.get_user(g.store_options)
        query = sqla.select(User).where(User.email == auser['email'])
        user = db.session.scalars(query).first()
        if (user is None):
            flash('Please register before attempting an SSO login')
            return redirect(url_for('auth.login'))

        login_user(user, False)
        flash('The user {} has successfully logged in!'.format(current_user.username))
        return redirect(url_for("main.index"))
        

    except Exception as e:
        return f"Authentication error: {str(e)}", 400