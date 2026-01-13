# Options d'API pour le projet ETL

Ce document liste les APIs publiques gratuites que vous pouvez utiliser dans votre projet ETL.

## APIs Disponibles

### 1. **JSONPlaceholder** (Recommandé)
- **URL**: `https://jsonplaceholder.typicode.com/users`
- **Type**: `api_type="jsonplaceholder"`
- **Description**: API de test gratuite avec 10 utilisateurs
- **Avantages**: 
  - Très stable et fiable
  - Pas de limite de requêtes
  - Données cohérentes
- **Données retournées**: id, nom (name), pays (address.country)
- **Données générées**: age (aléatoire 25-65), revenue (aléatoire 20000-80000)

### 2. **ReqRes**
- **URL**: `https://reqres.in/api/users`
- **Type**: `api_type="reqres"`
- **Description**: API de test pour l'apprentissage
- **Avantages**: 
  - Simple et rapide
  - Supporte la pagination
- **Données retournées**: id, nom (first_name + last_name)
- **Données générées**: age, pays, revenue

### 3. **Random User API**
- **URL**: `https://randomuser.me/api/`
- **Type**: `api_type="randomuser"`
- **Description**: Génère des utilisateurs aléatoires réalistes
- **Avantages**: 
  - Données très réalistes (noms, pays, âges)
  - Supporte plusieurs paramètres (nationalité, genre, etc.)
- **Données retournées**: id (UUID), nom, age (dob.age), pays (location.country)
- **Données générées**: revenue

### 4. **API Personnalisée**
- **Type**: `api_type="custom"`
- **Usage**: Fournir votre propre URL
- **Exemple**: `extract_api(api_url="https://votre-api.com/clients", api_type="custom")`

## Utilisation dans le Code

### Option 1: Utiliser une API par défaut
```python
df_api = extract_api(api_type="jsonplaceholder")
```

### Option 2: Utiliser une URL personnalisée
```python
df_api = extract_api(api_url="https://votre-api.com/clients", api_type="custom")
```

### Option 3: Changer l'API dans extract_client.py
Modifiez la ligne dans `extract/extract_client.py`:
```python
# Pour JSONPlaceholder (par défaut)
df_api = extract_api(api_type="jsonplaceholder")

# Pour ReqRes
df_api = extract_api(api_type="reqres")

# Pour Random User
df_api = extract_api(api_type="randomuser")
```

## Format de Données Attendu

Toutes les APIs sont mappées vers le format standard:
- `id`: Identifiant unique
- `nom`: Nom complet
- `age`: Âge (entier)
- `pays`: Nom du pays
- `revenue`: Revenu annuel (entier)

## Notes Importantes

1. **Limites de taux**: Certaines APIs peuvent avoir des limites de requêtes par minute/heure
2. **Stabilité**: JSONPlaceholder est la plus stable pour les tests
3. **Données réalistes**: Random User API fournit les données les plus réalistes
4. **Production**: Pour la production, utilisez votre propre API ou une API authentifiée
