import pandas as pd
import requests

def extract_api(api_url):
    """
    Extrait les données depuis une API REST et retourne un DataFrame pandas.
    
    Args:
        api_url (str): URL de l'API à interroger
        
    Returns:
        pd.DataFrame: DataFrame contenant les données de l'API
    """
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()  # Lève une exception si le statut HTTP n'est pas 200
        
        # Si la réponse est en JSON
        data = response.json()
        
        # Convertit en DataFrame
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, dict):
            # Si c'est un dictionnaire, essaie de trouver une clé contenant une liste
            if 'data' in data:
                df = pd.DataFrame(data['data'])
            else:
                df = pd.DataFrame([data])
        else:
            df = pd.DataFrame()
            
        return df
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de l'appel à l'API {api_url}: {e}")
        return pd.DataFrame()  # Retourne un DataFrame vide en cas d'erreur
    except Exception as e:
        print(f"Erreur lors du traitement de la réponse API: {e}")
        return pd.DataFrame()
