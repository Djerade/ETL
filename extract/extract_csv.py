import pandas as pd

def extract_csv(file_path):
    """
    Extrait les données d'un fichier CSV et retourne un DataFrame pandas.
    
    Args:
        file_path (str): Chemin vers le fichier CSV
        
    Returns:
        pd.DataFrame: DataFrame contenant les données du CSV
    """
    try:
        # Essaie plusieurs méthodes de lecture pour gérer différents formats
        df = pd.read_csv(file_path, quotechar='"', skipinitialspace=True)
        
        # Nettoie les colonnes qui pourraient avoir des guillemets ou espaces
        df.columns = df.columns.str.strip().str.replace('"', '')
        
        # Nettoie les données : supprime les guillemets et espaces
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].astype(str).str.replace('"', '').str.strip()
                # Remplace les chaînes vides par NaN
                df[col] = df[col].replace('', None)
        
        return df
    except FileNotFoundError:
        print(f"Erreur: Le fichier {file_path} n'existe pas.")
        return pd.DataFrame()  # Retourne un DataFrame vide en cas d'erreur
    except Exception as e:
        print(f"Erreur lors de la lecture du CSV {file_path}: {e}")
        return pd.DataFrame()
