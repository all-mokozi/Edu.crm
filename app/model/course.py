
class Course:   
 
    def __init__(self,id, title, teacher_id):
        self.__id=id
        self.__title=title
        self.__teacher_id=teacher_id
        self.student_ids=[]

    @property
    def id(self):
        return self.__id
    @id.setter
    def id(self,id):
        self.__id=id
    @property
    def title(self):
        return self.__title
    @title.setter
    def title(self,title):
        self.__title=title
    @property
    def teacher_id(self):
        return self.__teacher_id
    @teacher_id.setter
    def teacher_id(self,teacher_id):
        self.__teacher_id=teacher_id
    @property
    def title(self):
        return self.__title
    @title.setter
    def title(self,title):
        self.__title=title
    
   

    