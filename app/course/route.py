from flask import Blueprint, render_template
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