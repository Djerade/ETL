import pandas as pd

def extract_json(file_path):
    """
    Extrait les données d'un fichier JSON et retourne un DataFrame pandas.
    
    Args:
        file_path (str): Chemin vers le fichier JSON
        
    Returns:
        pd.DataFrame: DataFrame contenant les données du JSON
    """
    try:
        df = pd.read_json(file_path)
        return df
    except FileNotFoundError:
        print(f"Erreur: Le fichier {file_path} n'existe pas.")
        return pd.DataFrame()  # Retourne un DataFrame vide en cas d'erreur
    except Exception as e:
        print(f"Erreur lors de la lecture du JSON {file_path}: {e}")
        return pd.DataFrame()
