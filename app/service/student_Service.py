import uuid

from app.model.student import Student

class StudentService:
    students=[
    Student(1, "Jean Dupont", "jean.dupont@example.com","Mat_ism_2025", "2000-01-01", "Génie Logiciel"),
    Student(2, "Marie Curie", "marie.curie@example.com", "Mat_ism_2026", "1867-11-07", "Réseaux & Sécurité"),
    Student(3, "Jean Dupont", "jean.dupont@example.com","Mat_ism_2025", "2000-01-01", "Génie Logiciel"),
    Student(4, "Marie Curie", "marie.curie@example.com", "Mat_ism_2026", "1867-11-07", "Réseaux & Sécurité"),
    Student(5, "Jean Martin", "jean.martin@example.com","Mat_ism_2027", "1999-05-15", "Management Digital"),
    Student(6, "Sophie Durand", "sophie.durand@example.com", "Mat_ism_2028", "2001-08-20", "Management Digital"),
    Student(7, "Paul Lefevre", "paul.lefevre@example.com", "Mat_ism_2029", "1998-12-10", "Management Digital")


    ]
    
    # @staticmethod
    # def add_student(nom_complet, email, filiere, date_de_naissance):
    #     
    #     matricule = f"ISM-2026-{str(uuid.uuid4())[:4].upper()}"

    #   
    #     new_student = Student(
    #         nom_complet=nom_complet,
    #         email=email,
    #         matricule=matricule,
    #         filiere=filiere,
    #         date_de_naissance=date_de_naissance
    #     )

    #     try:
    #         db.session.add(new_student)
    #         db.session.commit()
    #         return new_student
    #     except Exception as e:
    #         db.session.rollback() # Annule en cas d'erreur (ex: email en double)
    #         raise e

    @staticmethod
    def add_student(nom_complet, email, filiere, date_de_naissance):
        matricule = f"ISM-2026-{str(uuid.uuid4())[:4].upper()}"

        new_student = Student(id=StudentService.get_next_id(),
            nom_complet=nom_complet,
            email=email,
            matricule=matricule,
            filiere=filiere,
            date_de_naissance=date_de_naissance
        )
        StudentService.students.append(new_student)
        return new_student
    @staticmethod
    def get_all_students():
     return StudentService.students
    @staticmethod
    def get_student_by_email(email):
        for student in StudentService.students:
            if student.email == email:
                return student
        return None
    @staticmethod
    def get_student_by_id(student_id):
        for student in StudentService.students:
            if student.id == student_id:
                return student
        return None
    @staticmethod   
    def delete_student(student_id):
        student = StudentService.get_student_by_id(student_id)
        if student:
            StudentService.students.remove(student)
            return True
        return False
    @staticmethod
    def filtrer_par_filiere(filiere):
        if not filiere:
            return StudentService.students
            
        resultat = []
        for student in StudentService.students:
            if student.filiere == filiere:
                resultat.append(student)
        
        return resultat 
    @staticmethod
    def recherche_par_nom_ou_filiere_ou_mat(mot):
        if not mot:
            return StudentService.students
        
        resultat = []
        terme=mot.lower()
        for student in StudentService.students:
            if terme in student.nom_complet.lower() or terme in student.matricule.lower() or terme in student.email.lower():
                resultat.append(student)
        
        return resultat
    
    @staticmethod
    def update(student_id, data):
        for s in StudentService.students:
            if s.id == student_id:
                s.nom_complet = data['nom']
                s.email = data['email']
                s.date_de_naissance = data['date_de_naissance']
                s.filiere = data['filiere']
                return True
        return False
                
        

    # @staticmethod
    # def get_all_students():
    #     # Remplace la liste par une requête SQL automatique
    #     # Équivalent à : SELECT * FROM students;
    #     return Student.query.all()
    # # @staticmethod
    # # def get_student_by_email(email):
    # #     return Student.query.filter_by(email=email).first()
    # @staticmethod
    # def pagination(page, per_page):
    #     return Student.query.paginate(page=page, per_page=per_page)
    @staticmethod
    def pagination(page, per_page, students):
        start = (page - 1) * per_page
        end = start + per_page
        total = len(students)
        return {
            'data': students[start:end],
            'total': total,
            'page': page,
            'per_page': per_page,
            'pages': (total + per_page - 1) // per_page
        }
    @staticmethod
    def get_next_id():
        if StudentService.students:
            return max(student.id for student in StudentService.students) + 1
        return 1