from flask import Flask
from model import db,User,Staff,Trek,Booking

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///sqlite.db"

db.init_app(app)

with app.app_context():
    db.create_all()
    print("Database and tables created!")

if __name__ == '__main__':
    app.run(debug=True)







