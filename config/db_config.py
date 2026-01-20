from sqlalchemy import create_engine
import os

def get_engine():
    # Récupère l'URL de la base de données depuis les variables d'environnement
    database_url = os.getenv(
        "DATABASE_URL",
        "postgresql://parfait:parfait@localhost:5432/etl_db"  # PostgreSQL par défaut
    )
    
    # Crée l'engine SQLAlchemy
    engine = create_engine(
        database_url,
        echo=False,  # Mettre à True pour voir les requêtes SQL dans les logs
        pool_pre_ping=True,  # Vérifie la connexion avant utilisation
        pool_size=5,  # Nombre de connexions dans le pool
        max_overflow=10  # Nombre maximum de connexions supplémentaires
    )
    
    return engine
