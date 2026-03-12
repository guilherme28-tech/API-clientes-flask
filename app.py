import os
import logging
from flask import Flask
from dotenv import load_dotenv
from database import db
from routes import routes
from flask_bcrypt import Bcrypt

load_dotenv()

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

db.init_app(app)

bcrypt = Bcrypt(app)

app.register_blueprint(routes)

import models


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
    