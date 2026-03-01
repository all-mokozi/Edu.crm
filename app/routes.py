from flask import Blueprint, session, redirect, url_for

main = Blueprint('main', __name__)

@main.route('/')
def index():
    # simple page to inspect session contents
    return f"Session user: {session.get('user')}"

@main.route('/dashboard')
def dashboard():
    if 'user' in session:
        return f"Bienvenue {session['user']} !"
    return redirect(url_for('auth.login'))
