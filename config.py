import os 

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY','default_secret_key')
    APP_NAME = os.environ.get('APP_NAME','EduCRM')
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    FLASK_DEBUG = os.getenv("FLASK_DEBUG", "True") == "True"
    FLASK_APP = os.getenv("FLASK_APP", "run.py")

