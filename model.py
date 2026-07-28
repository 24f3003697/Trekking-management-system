from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
# import app

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable = False)
    password_hash = db.Column(db.String(75), nullable = False)
    email = db.Column(db.String(150), unique = True)
    gender = db.Column(db.String(6), default = "")
    phone_number = db.Column(db.String(10))
    role = db.Column(db.String(30), default='user')
    is_blacklist=db.Column(db.Boolean,default=False)

# METHODS
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash,password)


    

  #  Entity relationship

    booking = db.relationship("Booking", backref="user", lazy = True)
    assigned_treks = db.relationship(
        'Trek',
        backref='assigned_staff',
        lazy=True,
        foreign_keys='Trek.assigned_staff_id'
    )
    staff_profile = db.relationship('Staff', backref='user', uselist=False)

    
class Staff(db.Model):
    __tablename__="staff"

    id = db.Column(db.Integer, primary_key=True,autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=True, nullable=False)
    email= db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(10), unique = True)
    year_of_experience=db.Column(db.Text)
    approval_status = db.Column(db.String(20), default='Pending')
    

class Trek(db.Model):
    __tablename__ = "trek"

    trek_id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(75), nullable= False)
    location = db.Column(db.Text, default="")
    duration = db.Column(db.Integer, nullable = False)
    price= db.Column(db.Integer, nullable=False)
    difficulty_level = db.Column(db.String(20), default="moderate")
    start_date =db.Column(db.DateTime)
    end_date= db.Column(db.DateTime)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'))
    slots= db.Column(db.Integer)
    status=db.Column(db.String(15),default="Open")

    assigned_staff_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    def booked_slots(self):
        return Booking.query.filter_by(trek_id=self.trek_id, status='Booked').count()

    def remaining_slots(self):
        return self.slots - self.booked_slots()

    

class Booking(db.Model):
    __tablename__="booking"

    id = db.Column(db.Integer, primary_key = True)
    staff_id = db.Column(db.Integer, db.ForeignKey("staff.id"), nullable= False)
    trek_id = db.Column(db.Integer, db.ForeignKey("trek.trek_id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"),nullable=False)
    date_of_booking = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(25), default="Booked")
    trek = db.relationship("Trek", backref="booking")


    



    


