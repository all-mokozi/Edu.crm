import os 

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default_secret_key')
    APP_NAME = os.environ.get('APP_NAME', 'EduCRM')

   
    database_url = os.environ.get(
        "DATABASE_URL", 
        "postgresql://neondb_owner:npg_9g6cNsxIGOYU@ep-soft-mountain-am4qo7pk-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require"
    )

    if database_url and database_url.startswith("postgresql://"):
        database_url = database_url.replace("postgresql://", "postgresql+psycopg2://", 1)

    SQLALCHEMY_DATABASE_URI = database_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300, 
    }