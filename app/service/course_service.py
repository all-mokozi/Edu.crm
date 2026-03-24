from app.model.course import Course
class CoursService:
    courses=[
        Course(1,'Java',1,),
        Course(2,'Python',1,),
        Course(3,'Java',3,),
        Course(4,'Python',2,),
        
        
    ]
    @staticmethod
    def ajouter_Etudiant_a_cours(course_id,student_id):
        for course in CoursService.courses:
            if course.id==course_id:
                if student_id not in course.student_ids:
                    course.student_ids.append(student_id)
                    
    @staticmethod
    def lister_cours():
        pass
                    
                    
                    
                
            
            