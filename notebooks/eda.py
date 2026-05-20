import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

username = "postgres"
password = "your_password"
host = "localhost"
port = "5432"
database = "banking_risk_db"

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

query = "SELECT * FROM transactions"

df = pd.read_sql(query, engine)

print(df.head())

# Fraud count
sns.countplot(x='isFraud', data=df)

plt.title("Fraud vs Non Fraud Transactions")

plt.show()