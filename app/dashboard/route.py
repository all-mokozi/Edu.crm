from app.auth.route import login_required
from flask import Blueprint, render_template
from app.service.student_Service import StudentService
from app.service.teacher_service import TeacherService
from app.service.course_service import CoursService

dashboard = Blueprint('dashboard', __name__)
@dashboard.route('/')
@login_required
def dash():
        return render_template('dashboard/index.html', students=len(StudentService.students),teachers=len(TeacherService.teachers),cours=len(CoursService.courses))