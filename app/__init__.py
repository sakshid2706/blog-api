# from flask import Flask

# def create_app():
#     app=Flask(__name__)

#     @app.route("/")
#     def home():
#         return {"message":"Blog API is running"}

#     return app

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
import os


jwt = JWTManager() 


db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Database configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

     # 🔐 JWT configuration
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "dev-secret-key")

    db.init_app(app)
    jwt.init_app(app)

    from app import model
    from app.routes import bp

    app.register_blueprint(bp)

    @app.route("/")
    def home():
        return {"message": "Blog API with DB is running 🚀"}

    return app