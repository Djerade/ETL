def _supports_schemas(engine):
    """
    Vérifie si la base de données supporte les schémas.
    SQLite ne supporte pas les schémas, contrairement à PostgreSQL/MySQL.
    """
    return engine.dialect.name != "sqlite"

def load_staging(df, engine):
    """
    Charge les données brutes dans la table staging.raw_clients.
    
    Args:
        df: DataFrame pandas contenant les données brutes
        engine: Engine SQLAlchemy pour la connexion à la base de données
    """
    table_name = "raw_clients"
    schema = "staging" if _supports_schemas(engine) else None
    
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