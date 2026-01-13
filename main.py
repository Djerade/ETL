from config.db_config import get_engine
from extract.extract_client import extract_all_sources
from transform.transform_clients import transform_clients
from load.load_dw import load_staging
from load.load_dw import load_dim_clients

def run_etl():
    engine = get_engine()

    df_raw = extract_all_sources()
    load_staging(df_raw, engine)

    df_transformed = transform_clients(df_raw)
    load_dim_clients(df_transformed, engine)

    print("ETL multi-sources exécuté avec succès")

if __name__ == "__main__":
    run_etl()