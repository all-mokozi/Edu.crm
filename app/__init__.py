from flask import Flask
from config import Config
from .auth.route import auth
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    
    app.register_blueprint(auth, url_prefix='/auth')
    
    return app