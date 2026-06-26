from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = "Users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique = True)
    mail_id = db.Column(db.String(150), unique = True)
    Name = db.Column(db.String(150), nullable = False)
    Gender = db.Column(db.String(6), nullable = False, default = "")
    Phone_number = db.Column(db.String(10), nullable = False)
    status = db.Column(db.String(10), nullable = False, default = "Inactive")
    bio = db.Column(db.Text, default = "")

  #  Entity relationship

    bookings = db.relationship("Booking", backref="user", lazy = True)
    
class Staff(db.Model):
    __tablename__="staff"

    id = db.Column(db.Integer, primary_key=True)
    name= db.Column(db.String(50), nullable=False)
    Email= db.Column(db.String(25), unique=True)
    phone = db.Column(db.Integer, unique = True)
    trip = db.Column(db.String(25))
    treks= db.relationship("Trek",backref="staff",lazy=True)

class Trek(db.Model):
    __tablename__ = "all_treks"

    trek_id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(75), nullable= False)
    description = db.Column(db.Text, default="")
    duration = db.Column(db.Integer, nullable = False)
    price= db.Column(db.Integer, nullable=False)
    difficulty_level = db.Column(db.String(20), default="Moderate")
    start_date =db.Column(db.DateTime)
    end_date= db.Column(db.DateTime)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'))


class Booking(db.Model):
    __tablename__="bookings"

    id = db.Column(db.Integer, primary_key = True)
    staff_id = db.Column(db.Integer, db.ForeignKey("staff.id"), nullable= False)
    trek_id = db.Column(db.Integer, db.ForeignKey("all_treks.trek_id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("Users.id"),nullable=False)
    date_of_booking = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(25), default="Pending")
    trek = db.relationship("Trek", backref="bookings")
    


