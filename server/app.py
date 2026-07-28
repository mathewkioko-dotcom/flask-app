from flask import Flask
from flask_migrate import Migrate

from .models import db
from .routes import bp

migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config["TESTING"] = False
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout_app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["FLASK_RUN_HOST"] = "127.0.0.1"
    app.config["FLASK_RUN_PORT"] = 5555

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(bp)
    return app


app = create_app()
