from flask import Blueprint, render_template, redirect, url_for, flash, session, request
from app.auth.route import login_required
from app.service.student_Service import StudentService
from app.service.teacher_service import TeacherService
teacher = Blueprint('teacher', __name__)
@teacher.route('/')
@login_required
def lister_professeurs():
    
    num_page = request.args.get('page', 1, type=int)
    teachers = TeacherService.get_all_teachers()
    pagination = StudentService.pagination(num_page, per_page=3, students=teachers)

    return render_template('teacher/professors.html',
                            teachers=pagination['data'], 
                            pagination=pagination)
@teacher.route('/add', methods=['GET', 'POST'])
@login_required
def ajouter_professeur():
    if request.method == 'POST':
        nom = request.form.get('nom')
        email = request.form.get('email')
        specialite = request.form.get('specialite')
        teacher_exite = TeacherService.get_teacher_by_email(email)
        if teacher_exite:
            flash('Un professeur avec cet email existe déjà.', 'error')
            return render_template('teacher/ajouter_professeur.html')

        TeacherService.create_teacher(nom, email, specialite)
        flash('Professeur ajouté avec succès.', 'success')
        
        return redirect(url_for('teacher.lister_professeurs'))
    
    return render_template('teacher/ajouter_professeur.html')
@teacher.route('/delete/<int:teacher_id>',methods=["POST"] )
@login_required
def supprimer_professeur(teacher_id):
    success=TeacherService.delete_teacher(teacher_id)
    if success:
        flash('Le professeur a ete supprimer avec succes .','success')
    else:
        flash('Erreur de suppression du prof.','error')
    return redirect(url_for('teacher.lister_professeurs'))
        
    
