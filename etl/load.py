from sqlalchemy import create_engine

def load_data(df):

    username = "postgres"
    password = "Soham2881"
    host = "localhost"
    port = "5432"
    database = "banking_risk_db"

    engine = create_engine(
        f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
    )

    df.to_sql(
        "transactions",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data Loaded Successfully Into PostgreSQL")