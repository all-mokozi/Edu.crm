from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.auth.route import login_required
from app.service.student_Service import StudentService
etudiant= Blueprint('etudiant', __name__)


@etudiant.route('/create', methods=['GET', 'POST'])
@login_required
def ajouter_etudiant():
    if request.method == 'POST':
        nom = request.form.get('nom')
        prenom = request.form.get('prenom')
        email = request.form.get('email')
        filiere = request.form.get('filiere')
        date_de_naissance = request.form.get('date_de_naissance')
        nom_Complet = f"{nom} {prenom}"
        etudiant_exite = StudentService.get_student_by_email(email)
        if etudiant_exite:
            flash('Un étudiant avec cet email existe déjà.', 'error')
            return render_template('student/ajouter_etudiant.html')

        StudentService.add_student(nom_Complet, email, filiere, date_de_naissance )
        flash('Étudiant ajouté avec succès.', 'success')
        
        return redirect(url_for('etudiant.list_students'))
    
    return render_template('student/ajouter_etudiant.html')

@etudiant.route('/')
@login_required
def list_students():
    num_page = request.args.get('page', 1, type=int)
    filtre=request.args.get('filiere')
    terme=request.args.get('search')
    
    

    etudiants = StudentService.get_all_students()
    if filtre:
        etudiants=StudentService.filtrer_par_filiere(filtre)
    if terme:
        etudiants=StudentService.recherche_par_nom_ou_filiere_ou_mat(terme)
   
    pagination = StudentService.pagination ( num_page, per_page=3,students=etudiants)
    return render_template('student/students.html',
                            students=pagination['data'],
                              pagination=pagination)



@etudiant.route('/delete/<int:student_id>', methods=['POST'])
@login_required
def delete_student(student_id):
    success = StudentService.delete_student(student_id)
    if success:
        flash('Étudiant supprimé avec succès.', 'success')
    else:
        flash('Étudiant non trouvé.', 'error')
    return redirect(url_for('etudiant.list_students'))

@etudiant.route('/update/<int:student_id>', methods=['GET', 'POST'])
@login_required
def modifier_etudiant(student_id):
    student = StudentService.get_student_by_id(student_id)
    
    if request.method == 'POST':
        data = {
            'prenom': request.form.get('prenom'),
            'nom': request.form.get('nom'),
            'email': request.form.get('email'),
            'date_de_naissance': request.form.get('date_de_naissance'),
            'filiere': request.form.get('filiere')
        }
        
        if StudentService.update(student_id, data):
            flash("Profil mis à jour avec succès !", "success")
            return redirect(url_for('etudiant.list_students'))

    return render_template('student/modifier.html', student=student)