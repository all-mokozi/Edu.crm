
from datetime import datetime
class Student():
    
    
   
    # __tablename__ = 'students'

    # id = db.Column(db.Integer, primary_key=True)
    # nom_complet = db.Column(db.String(100), nullable=False)
    # email = db.Column(db.String(100), nullable=False, unique=True)
    # matricule = db.Column(db.String(50), nullable=False,unique=True)
    # date_de_naissance = db.Column(db.Date, nullable=False)
    # filiere = db.Column(db.String(100), nullable=False)

    def __init__(self ,id, nom_complet, email, matricule, date_de_naissance, filiere):
        self.__id = id
        self.__nom_complet = nom_complet
        self.__email = email
        self.__matricule = matricule
        self.__date_de_naissance = date_de_naissance
        self.__filiere = filiere  
    @property
    def id(self):
        return self.__id
    @id.setter
    def setId(self,id):
        self.__id=id
    @property
    def nom_complet(self):
        return self.__nom_complet
    
    @nom_complet.setter
    def nom_complet(self,nom_complet):
        self.__nom_complet=nom_complet
    @property
    def email(self):
        return self.__email
    @email.setter
    def email(self,email):
        self.__email=email
    @property
    def matricule(self):
        return self.__matricule
    
    @matricule.setter
    def matricule(self,matricule):
        self.__matricule=matricule
    @property
    def date_de_naissance(self):
        return self.__date_de_naissance
    
    @date_de_naissance.setter
    def date_de_naissance(self,date_de_naissance):
        self.__date_de_naissance=date_de_naissance
    @property
    def filiere(self):
        return self.__filiere
    
    @filiere.setter
    def filiere(self,filiere):
        self.__filiere=filiere
