import pandas as pd

def transform_data(df):

    print("\nStarting Data Transformation...\n")

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.fillna(0)

    # Convert numeric columns
    numeric_cols = [
        'amount',
        'oldbalanceOrg',
        'newbalanceOrig',
        'oldbalanceDest',
        'newbalanceDest'
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col])

    # Fraud columns
    df['isFraud'] = df['isFraud'].astype(int)
    df['isFlaggedFraud'] = df['isFlaggedFraud'].astype(int)

    # Create transaction_id
    df['transaction_id'] = range(1, len(df) + 1)

    print("Transformation Completed Successfully\n")

    return df