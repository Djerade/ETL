from sqlalchemy import text

def _supports_schemas(engine):
    """
    Vérifie si la base de données supporte les schémas.
    SQLite ne supporte pas les schémas, contrairement à PostgreSQL/MySQL.
    """
    return engine.dialect.name != "sqlite"

def _create_schema_if_not_exists(engine, schema_name):
    """
    Crée un schéma dans la base de données s'il n'existe pas déjà.
    
    Args:
        engine: Engine SQLAlchemy
        schema_name: Nom du schéma à créer
    """
    if not _supports_schemas(engine):
        return  # SQLite ne supporte pas les schémas
    
    try:
        with engine.connect() as conn:
            # Crée le schéma s'il n'existe pas (syntaxe PostgreSQL)
            if engine.dialect.name == "postgresql":
                conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))
            elif engine.dialect.name in ["mysql", "mariadb"]:
                conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))
            conn.commit()
            print(f"✓ Schéma '{schema_name}' vérifié/créé")
    except Exception as e:
        print(f"⚠ Erreur lors de la création du schéma '{schema_name}': {e}")

def load_staging(df, engine):
    """
    Charge les données brutes dans la table staging.raw_clients.
    
    Args:
        df: DataFrame pandas contenant les données brutes
        engine: Engine SQLAlchemy pour la connexion à la base de données
    """
    table_name = "raw_clients"
    schema = "staging" if _supports_schemas(engine) else None
    
    # Crée le schéma s'il n'existe pas (pour PostgreSQL/MySQL)
    if schema:
        _create_schema_if_not_exists(engine, schema)
    
    # Pour SQLite, on utilise un préfixe dans le nom de la table
    if not _supports_schemas(engine):
        table_name = "staging_raw_clients"
    
    df.to_sql(
        table_name,
        schema=schema,
        con=engine,
        if_exists="replace",
        index=False
    )
    print(f"✓ Données chargées dans {schema + '.' if schema else ''}{table_name}")

def load_dim_clients(df, engine):
    """
    Charge les données transformées dans la table dw_core.dim_clients.
    
    Args:
        df: DataFrame pandas contenant les données transformées
        engine: Engine SQLAlchemy pour la connexion à la base de données
    """
    # Sélectionne uniquement les colonnes nécessaires pour la dimension
    df_dim = df[["id", "nom", "age", "pays", "categorie_revenu"]]
    
    table_name = "dim_clients"
    schema = "dw_core" if _supports_schemas(engine) else None
    
    # Crée le schéma s'il n'existe pas (pour PostgreSQL/MySQL)
    if schema:
        _create_schema_if_not_exists(engine, schema)
    
    # Pour SQLite, on utilise un préfixe dans le nom de la table
    if not _supports_schemas(engine):
        table_name = "dw_core_dim_clients"
    
    df_dim.to_sql(
        table_name,
        schema=schema,
        con=engine,
        if_exists="replace",
        index=False
    )
    print(f"✓ Données chargées dans {schema + '.' if schema else ''}{table_name}")