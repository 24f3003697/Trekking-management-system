import sys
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

@app.route('/reset_db')
def reset_db():
    with app.app_context():
        db.drop_all()
        db.create_all()
        seed_database()
    return "Database has been reset and fully seeded with the new Indian dataset! You can now go back to <a href='/user/login'>Login</a>"

import routes

if __name__ == '__main__':
    app.run(debug=True)
