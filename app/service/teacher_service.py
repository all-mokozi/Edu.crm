

from app.model.teacher import Teacher



class TeacherService:
    teachers=[
        Teacher(
            id=1,
            nom="John Doe",
            email="john.doe@example.com",
            specialite="Mathematiques"
        ),
        Teacher(
            id=2,
            nom="Jane Smith",
            email="jane.smith@example.com",
            specialite="Physique"
        ),
        Teacher(
            id=6,
            nom="Alice Johnson",
            email="alice.johnson@example.com",
            specialite="Chimie"
        ),
        Teacher(
            id=4,
            nom="Bob Brown",
            email="bob.brown@example.com",
            specialite="Biologie"
        )
        ,
        Teacher(
            id=5,
            nom="Alice Johnson",
            email="alice.johnson@example.com",
            specialite="Chimie"
        ),
        Teacher(
            id=3,
            nom="Bob Brown",
            email="bob.brown@example.com",
            specialite="Biologie"
        )


    ]
    @staticmethod
    def get_all_teachers():
        return sorted(TeacherService.teachers, key=lambda t: t.id)

    @staticmethod
    def get_teacher_by_email(email):
        for teacher in TeacherService.teachers:
            if teacher.email == email:
                return teacher
        return None

    # @staticmethod
    # def create_teacher(nom, email, specialite):
        
    #     TeacherService.teachers.append(Teacher(
    #         id=len(TeacherService.teachers) + 1,
    #         nom=nom,
    #         email=email,
    #         specialite=specialite
    #     ))
    #     return TeacherService.teachers[-1]

    @staticmethod
    def create_teacher(nom, email, specialite):
        if TeacherService.get_teacher_by_email(email):
            return None 

        last_id = max([t.id for t in TeacherService.teachers], default=0)
        new_id = last_id + 1

        new_teacher = Teacher(
            id=new_id,
            nom=nom,
            email=email,
            specialite=specialite
        )
        TeacherService.teachers.append(new_teacher)
        return new_teacher

    @staticmethod
    def delete_teacher(teacher_id):
        teacher = TeacherService.get_teacher_by_id(teacher_id)
        if teacher:
            TeacherService.teachers.remove(teacher)
            return True
        return False
    
    
    @staticmethod
    def get_teacher_by_id(teacher_id):
            for teacher in TeacherService.teachers:
                if teacher.id == teacher_id:
                    return teacher
            return None
        
    @staticmethod
    def update(teacher_id, data):
        for t in TeacherService.teachers:
            if t.id == teacher_id:
                t.nom = data['nom']
                t.email = data['email']
                t.specialite = data['specialite'] 
                return True
        return False
    @staticmethod
    def recherche_par_nom_ou_filiere_ou_mat(mot):
        if not mot:
            return TeacherService.teachers
        
        resultat = []
        terme=mot.lower()
        for teacher in TeacherService.teachers:
            if terme in teacher.nom or terme in teacher.email :
                resultat.append(teacher)
        
        return resultat