from app import app, db
from app.main.models import Course , Major, Student
from config  import Config

import sqlalchemy as sqla
import sqlalchemy.orm as sqlo
import os


app.app_context().push()

db.create_all()

