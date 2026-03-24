from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
from config import Config


# db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # db.init_app(app)

    # with app.app_context():
    #     db.create_all()

    from app.auth.route import auth
    from app.student.route import etudiant
    from app.dashboard.route import dashboard
    from app.teacher.route import teacher
    from app.course.route import course


 
    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(etudiant, url_prefix='/students')
    app.register_blueprint(dashboard)
    app.register_blueprint(teacher, url_prefix='/teachers')
    app.register_blueprint(course,url_prefix='/courses')

    return app