import pandas as pd
import requests
import random

def extract_api(api_url=None, api_type="jsonplaceholder"):
    """
    Extrait les données depuis une API REST et retourne un DataFrame pandas.
    Supporte plusieurs APIs publiques gratuites.
    
    Args:
        api_url (str, optional): URL personnalisée de l'API à interroger.
                                 Si None, utilise une API par défaut selon api_type.
        api_type (str): Type d'API à utiliser. Options:
            - "jsonplaceholder": JSONPlaceholder API (utilisateurs de test)
            - "reqres": ReqRes API (utilisateurs de test)
            - "randomuser": Random User API (utilisateurs aléatoires)
            - "custom": Utilise api_url fourni
    
    Returns:
        pd.DataFrame: DataFrame contenant les données de l'API avec colonnes:
                     id, nom, age, pays, revenue
    """
    
    # Définition des URLs d'API par défaut
    api_urls = {
        "jsonplaceholder": "https://jsonplaceholder.typicode.com/users",
        "reqres": "https://reqres.in/api/users?per_page=10",
        "randomuser": "https://randomuser.me/api/?results=10",
        "custom": api_url if api_url else None
    }
    
    # Sélection de l'URL à utiliser
    if api_url:
        url_to_use = api_url
    elif api_type in api_urls and api_urls[api_type]:
        url_to_use = api_urls[api_type]
    else:
        print(f"⚠ API: Type '{api_type}' non reconnu ou URL manquante")
        return pd.DataFrame()
    
    try:
        response = requests.get(url_to_use, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Traitement selon le type d'API
        if api_type == "jsonplaceholder":
            df = _process_jsonplaceholder(data)
        elif api_type == "reqres":
            df = _process_reqres(data)
        elif api_type == "randomuser":
            df = _process_randomuser(data)
        else:
            # Traitement générique
            df = _process_generic(data)
        
        return df
        
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de l'appel à l'API {url_to_use}: {e}")
        return pd.DataFrame()
    except Exception as e:
        print(f"Erreur lors du traitement de la réponse API: {e}")
        return pd.DataFrame()


def _process_jsonplaceholder(data):
    """Traite les données de JSONPlaceholder API"""
    if isinstance(data, list):
        clients = []
        # Liste de pays pour générer des données réalistes
        pays_list = ["France", "Togo", "Ghana", "Benin", "Côte d'Ivoire", "Sénégal", "Mali", "Burkina Faso"]
        
        for user in data:
            # JSONPlaceholder n'a pas de pays dans l'adresse, on en génère un aléatoire
            clients.append({
                "id": user.get("id", None),
                "nom": user.get("name", ""),
                "age": random.randint(25, 65),  # JSONPlaceholder n'a pas d'âge
                "pays": random.choice(pays_list),  # Génère un pays aléatoire
                "revenue": random.randint(20000, 80000)  # Génère un revenu aléatoire
            })
        return pd.DataFrame(clients)
    return pd.DataFrame()


def _process_reqres(data):
    """Traite les données de ReqRes API"""
    users = data.get("data", [])
    if isinstance(users, list):
        clients = []
        for user in users:
            clients.append({
                "id": user.get("id", None),
                "nom": f"{user.get('first_name', '')} {user.get('last_name', '')}".strip(),
                "age": random.randint(25, 65),  # ReqRes n'a pas d'âge
                "pays": "Unknown",  # ReqRes n'a pas de pays
                "revenue": random.randint(20000, 80000)  # Génère un revenu aléatoire
            })
        return pd.DataFrame(clients)
    return pd.DataFrame()


def _process_randomuser(data):
    """Traite les données de Random User API"""
    users = data.get("results", [])
    if isinstance(users, list):
        clients = []
        for user in users:
            clients.append({
                "id": user.get("login", {}).get("uuid", "").replace("-", "")[:8],  # Utilise UUID comme ID
                "nom": f"{user.get('name', {}).get('first', '')} {user.get('name', {}).get('last', '')}".strip(),
                "age": user.get("dob", {}).get("age", None),
                "pays": user.get("location", {}).get("country", "Unknown"),
                "revenue": random.randint(20000, 80000)  # Génère un revenu aléatoire
            })
        return pd.DataFrame(clients)
    return pd.DataFrame()


def _process_generic(data):
    """Traitement générique pour autres APIs"""
    if isinstance(data, list):
        df = pd.DataFrame(data)
    elif isinstance(data, dict):
        if 'data' in data:
            df = pd.DataFrame(data['data'])
        elif 'results' in data:
            df = pd.DataFrame(data['results'])
        else:
            df = pd.DataFrame([data])
    else:
        df = pd.DataFrame()
    
    # Essaie de mapper les colonnes vers le format attendu
    if not df.empty:
        column_mapping = {
            'name': 'nom',
            'first_name': 'nom',
            'firstName': 'nom',
            'country': 'pays',
            'age': 'age',
            'revenue': 'revenue',
            'salary': 'revenue',
            'income': 'revenue'
        }
        
        # Renomme les colonnes si possible
        df = df.rename(columns=column_mapping)
        
        # Vérifie que les colonnes requises existent
        required_cols = ['id', 'nom', 'age', 'pays', 'revenue']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            print(f"⚠ API: Colonnes manquantes après mapping: {missing_cols}")
    
    return df
