from app.auth.route import login_required
from flask import Blueprint, render_template
from app.service.student_Service import StudentService

dashboard = Blueprint('dashboard', __name__)
@dashboard.route('/')
@login_required
def dash():
        return render_template('dashboard/index.html', students=StudentService.get_all_students())