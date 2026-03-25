# EduCRM

## Description
EduCRM est un système de gestion CRM éducatif développé avec Flask. Il permet de gérer les étudiants, les professeurs et les cours dans un environnement éducatif.

## Fonctionnalités
- **Authentification** : Système de connexion pour les utilisateurs
- **Gestion des étudiants** : Ajouter, modifier et lister les étudiants
- **Gestion des professeurs** : Ajouter, modifier et lister les professeurs
- **Gestion des cours** : Créer et gérer les cours
- **Tableau de bord** : Interface d'administration pour visualiser les données

## Technologies utilisées
- **Backend** : Flask
- **Base de données** : PostgreSQL (hébergé sur Neon)
- **ORM** : SQLAlchemy
- **Formulaires** : WTForms
- **Authentification** : Flask-Login, bcrypt
- **Templates** : Jinja2 (HTML)

## Installation

1. Clonez le dépôt :
   ```
   git clone <url-du-depot>
   cd edu.crm
   ```

2. Créez un environnement virtuel :
   ```
   python -m venv .venv
   .venv\Scripts\activate  # Sur Windows
   ```

3. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```

4. Configurez les variables d'environnement :
   Créez un fichier `.env` à la racine avec :
   ```
   SECRET_KEY=votre_cle_secrete
   APP_NAME=EduCRM
   DATABASE_URL=votre_url_neon
   ```

5. Lancez l'application :
   ```
   python run.py
   ```

L'application sera accessible sur `http://localhost:5000`.

## Structure du projet
```
edu.crm/
├── app/
│   ├── auth/          # Routes d'authentification
│   ├── course/        # Routes des cours
│   ├── dashboard/     # Routes du tableau de bord
│   ├── model/         # Modèles de données
│   ├── service/       # Services métier
│   ├── student/       # Routes des étudiants
│   ├── teacher/       # Routes des professeurs
│   └── templates/     # Templates HTML
├── config.py          # Configuration
├── requirements.txt   # Dépendances
└── run.py            # Point d'entrée
```

## Utilisation
- Accédez au tableau de bord via `/`
- Gérez les étudiants via `/students`
- Gérez les professeurs via `/teachers`
- Gérez les cours via `/courses`

## Contribution
1. Fork le projet
2. Créez une branche pour votre fonctionnalité
3. Commitez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## Licence
Ce projet est sous licence MIT.