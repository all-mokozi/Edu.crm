from flask import Blueprint, render_template,request,redirect, url_for, flash
from app.service.course_service import CoursService
from app.service.student_Service import StudentService
from app.service.teacher_service import TeacherService
from app.auth.route import login_required

course = Blueprint('course', __name__)

@course.route('/')
@login_required
def lister_course():
    cours = CoursService.courses
     
    
    
   
    return render_template(
        'courses/list.html', 
        courses=cours,
        student_service=StudentService,
        get_teacher_by_id=TeacherService.get_teacher_by_id
    )
    




@course.route('/inscrire', methods=['GET', 'POST'])
@login_required
def inscrire_etudiant():
    if request.method == 'POST':
        c_id = int(request.form.get('course_id'))
        s_id = int(request.form.get('student_id'))
        CoursService.ajouter_Etudiant_a_cours(c_id, s_id)
        return redirect(url_for('course.lister_course'))

 
    selected_student_id = request.args.get('student_id', type=int)
    
    return render_template(
        'courses/inscription.html',
        courses=CoursService.courses,
        all_students=StudentService.get_all_students(),
        selected_student_id=selected_student_id 
    )
    
@course.route('/details/<int:id>')
@login_required
def details_cours(id):
    inscrits = CoursService.lister_etudiants_par_cours(id)
    
    le_cours = next((c for c in CoursService.courses if c.id == id), None)
    
    if not le_cours:
        flash("Ce cours n'existe pas.", "error")
        return redirect(url_for('course.lister_course'))

    return render_template(
        'courses/details.html', 
        students=inscrits, 
        course=le_cours
    )