from sqlalchemy import create_engine
import os

def get_engine():
    """
    Crée et retourne un engine SQLAlchemy pour la connexion à la base de données.
    
    Par défaut, utilise SQLite (fichier local) pour faciliter le développement.
    Pour utiliser PostgreSQL ou MySQL, modifiez la variable d'environnement DATABASE_URL.
    
    Returns:
        sqlalchemy.engine.Engine: Engine SQLAlchemy configuré
    """
    # Récupère l'URL de la base de données depuis les variables d'environnement
    # ou utilise SQLite par défaut
    database_url = os.getenv(
        "DATABASE_URL",
        "sqlite:///etl_database.db"  # Base de données SQLite locale par défaut
    )
    
    # Crée l'engine SQLAlchemy
    engine = create_engine(
        database_url,
        echo=False,  # Mettre à True pour voir les requêtes SQL dans les logs
        future=True
    )
    
    return engine
