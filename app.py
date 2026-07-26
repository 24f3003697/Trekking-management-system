import sys

# Prevent circular import issues when app.py is run directly as __main__
if __name__ == '__main__':
    sys.modules['app'] = sys.modules[__name__]

from flask import Flask

from model import db
from record import seed_database

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///sqlite.db"
app.config["SECRET_KEY"] = "himanshisecretcode"


db.init_app(app)

with app.app_context():
    db.create_all()
    seed_database()

import routes

if __name__ == '__main__':
    app.run(debug=True)
