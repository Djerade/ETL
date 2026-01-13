import pandas as pd

def extract_excel(file_path):
    """
    Extrait les données d'un fichier Excel et retourne un DataFrame pandas.
    
    Args:
        file_path (str): Chemin vers le fichier Excel (.xlsx, .xls)
        
    Returns:
        pd.DataFrame: DataFrame contenant les données de l'Excel
    """
    try:
        df = pd.read_excel(file_path)
        return df
    except FileNotFoundError:
        print(f"Erreur: Le fichier {file_path} n'existe pas.")
        return pd.DataFrame()  # Retourne un DataFrame vide en cas d'erreur
    except Exception as e:
        print(f"Erreur lors de la lecture de l'Excel {file_path}: {e}")
        return pd.DataFrame()
