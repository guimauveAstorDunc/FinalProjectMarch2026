from app import mail
from app.main.models import InstructorData
from flask import render_template, current_app
from flask_mail import Message

def send_email(subject, sender, recipients, text_body, html_body):
    msg = Message(subject=subject, sender=sender, recipients=recipients)
    msg.body = text_body; msg.html = html_body
    mail.send(msg)

def send_verification_email(instr_data : InstructorData):
    token = instr_data.get_verify_email_token()
    send_email('[PLA Recruiter Assistant] Verify Your Email',
               sender = current_app.config['ADMINS'][0],
               recipients = [instr_data.email],
               text_body = render_template('email/verify_email.txt',
                                           instructor=instr_data, token=token),
               html_body = render_template('email/verify_email.html',
                                           instructor=instr_data, token=token))
