from app.model.course import Course
from app.service.student_Service import StudentService

class CoursService:
    courses = [
        Course(1, 'Java', 1),
        Course(2, 'Python', 1),
        Course(3, 'Java', 3),
        Course(4, 'Python', 2),
    ]

    @staticmethod
    def ajouter_Etudiant_a_cours(course_id, student_id):
        for course in CoursService.courses:
            if course.id == course_id:
                if student_id not in course.student_ids:
                    course.student_ids.append(student_id)
                    return True
        return False

    @staticmethod
    def get_course_by_id(course_id):
        return next((c for c in CoursService.courses if c.id == course_id), None)

    @staticmethod
    def lister_etudiants_par_cours(course_id):
        etudiants_inscrits = []
        
        course_trouve = next((c for c in CoursService.courses if c.id == course_id), None)
        
        if course_trouve:
            for s_id in course_trouve.student_ids:
                student = StudentService.get_student_by_id(s_id) 
                if student:
                    etudiants_inscrits.append(student)
        
        return etudiants_inscrits
                    
                
            
            