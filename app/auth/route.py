from flask import Blueprint, render_template, redirect, url_for, flash, session, request
from functools import wraps

auth = Blueprint('auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
       
        if 'user' not in session:
            flash("Veuillez vous connecter pour accéder à cette page.", "danger")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username == 'admin' and password == 'password':
            session['user'] = username 
            flash('Connexion réussie !', 'success') 
            return redirect(url_for('auth.test')) 
        else:
            flash('Identifiants invalides.', 'danger') 
    
    return render_template('auth/login.html')

@auth.route('/test')
@login_required # Applique ton décorateur ici [cite: 53]
def test():
    return f"Bravo {session['user']}, tu es connecté et le décorateur fonctionne !"

@auth.route('/admin_seulement')
@login_required
def secret():
    return f"Bienvenue dans la zone secrète, {session['user']} !"

@auth.route('/logout')
def logout():
    session.pop('user', None) # Supprime l'utilisateur de la session [cite: 51, 52]
    flash('Vous avez été déconnecté.', 'success') 
    return redirect(url_for('auth.login'))