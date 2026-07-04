import sys
# Prevent circular import issues when app.py is run directly as __main__
if __name__ == '__main__':
    sys.modules['app'] = sys.modules[__name__]

from flask import Flask, render_template, request, redirect, url_for, flash
from model import db,User,Staff,Trek,Booking
from werkzeug.security import  generate_password_hash



app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///sqlite.db"
app.config["SECRET_KEY"] = "himanshisecretcode"

db.init_app(app)

#admin data:

with app.app_context():
    db.create_all()
    admin = User.query.filter_by(email="admin123@gmail.com").first()

    if admin:
        print("admin already exist")

    else:
        admin = User(

            email = "admin123@gmail.com",
            name = "admin",
            gender = "Female",
            phone_number = 9971220000,
            role = "admin"
            )
        admin.password('admin123')

        db.session.add(admin)
        db.session.commit()

    print("admin created successfully")
    
import routes

if __name__ == '__main__':
    app.run(debug=True)












