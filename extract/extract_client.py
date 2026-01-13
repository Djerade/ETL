import pandas as pd

from extract.extract_csv import extract_csv
from extract.extract_excel import extract_excel
from extract.extract_json import extract_json
from extract.extract_api import extract_api

def extract_all_sources():
    """
    Extrait les données depuis toutes les sources disponibles (CSV, Excel, JSON, API)
    et les combine en un seul DataFrame.
    
    Returns:
        pd.DataFrame: DataFrame combiné contenant toutes les données extraites
    """
    # Extraction depuis chaque source
    df_csv = extract_csv("data/clients.csv")
    df_excel = extract_excel("data/clients.xlsx")
    df_json = extract_json("data/clients.json")
    # Utilise JSONPlaceholder API (gratuite et publique)
    # Autres options: "reqres", "randomuser", ou une URL personnalisée
    df_api = extract_api(api_type="jsonplaceholder")
    
    # Liste des DataFrames à combiner (exclut les DataFrames vides)
    dataframes = []
    for name, df in [("CSV", df_csv), ("Excel", df_excel), ("JSON", df_json), ("API", df_api)]:
        if not df.empty:
            dataframes.append(df)
            print(f"✓ {name}: {len(df)} lignes extraites")
        else:
            print(f"⚠ {name}: Aucune donnée extraite")
    
    # Combine tous les DataFrames en un seul
    if dataframes:
        df_all = pd.concat(dataframes, ignore_index=True)
        print(f"\n✓ Total: {len(df_all)} lignes combinées")
        return df_all
    else:
        print("\n⚠ Aucune donnée n'a pu être extraite")
        return pd.DataFrame()  # Retourne un DataFrame vide si aucune source n'a fonctionné