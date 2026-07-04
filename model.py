from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import app

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    password_hash = db.Column(db.String(75), nullable = False)
    email = db.Column(db.String(150), unique = True)
    name = db.Column(db.String(150), nullable = False)
    gender = db.Column(db.String(6), default = "")
    phone_number = db.Column(db.String(10), default="NuLL")
    role = db.Column(db.String(30), default='user')

   
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash,password)


    

  #  Entity relationship

    booking = db.relationship("Booking", backref="user", lazy = True)
    
class Staff(db.Model):
    __tablename__="staff"

    id = db.Column(db.Integer, primary_key=True)
    name= db.Column(db.String(50), nullable=False)
    email= db.Column(db.String(25), unique=True)
    phone = db.Column(db.Integer, unique = True)
    trip = db.Column(db.String(25))
    treks= db.relationship("Trek",backref="staff",lazy=True)

class Trek(db.Model):
    __tablename__ = "trek"

    trek_id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(75), nullable= False)
    description = db.Column(db.Text, default="")
    duration = db.Column(db.Integer, nullable = False)
    price= db.Column(db.Integer, nullable=False)
    difficulty_level = db.Column(db.String(20), default="moderate")
    start_date =db.Column(db.DateTime)
    end_date= db.Column(db.DateTime)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'))


class Booking(db.Model):
    __tablename__="booking"

    id = db.Column(db.Integer, primary_key = True)
    staff_id = db.Column(db.Integer, db.ForeignKey("staff.id"), nullable= False)
    trek_id = db.Column(db.Integer, db.ForeignKey("trek.trek_id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"),nullable=False)
    date_of_booking = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(25), default="pending")
    trek = db.relationship("Trek", backref="booking")


    



    


