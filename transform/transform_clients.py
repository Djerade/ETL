def transform_clients(df):
    """
    Transforme les données clients : nettoie et enrichit le DataFrame.
    
    Args:
        df: DataFrame pandas contenant les données clients brutes
        
    Returns:
        pd.DataFrame: DataFrame transformé avec les données nettoyées et enrichies
    """
    # Crée une copie pour éviter les warnings de modification
    df = df.copy()
    
    # Supprime les lignes où l'âge est manquant
    df = df.dropna(subset=["age"])
    
    # Supprime les doubloons
    df = df.drop_duplicates()
    
    # Remplit les pays manquants par "Unknown"
    df["pays"] = df["pays"].fillna("Unknown")

    # Crée une catégorie de revenu basée sur le montant
    df["categorie_revenu"] = df["revenue"].apply(
        lambda x: "Élevé" if x >= 40000 else "Faible"
    )
    return df