from app import create_app

app = create_app()

if __name__ == '__main__':
    # with app.app_context():
    #     # Cette ligne va lire tes modèles et créer les tables sur Neon
    #     db.create_all() 
    #     print("✅ Base de données Neon synchronisée !")
        
    app.run(debug=True)