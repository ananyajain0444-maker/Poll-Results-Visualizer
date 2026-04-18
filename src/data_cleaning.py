import pandas as pd

def clean_data(df):
    print("🧹 Cleaning data...")

    # Remove duplicates
    df = df.drop_duplicates()

    # Drop missing values
    df = df.dropna()

    # Standardize text columns
    df['Preferred Tool'] = df['Preferred Tool'].str.strip().str.title()

    # Convert types
    df['Satisfaction'] = pd.to_numeric(df['Satisfaction'], errors='coerce')
    df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')

    # Feature engineering
    df['Date'] = df['Timestamp'].dt.date
    df['Feedback Length'] = df['Feedback'].astype(str).apply(len)

    print("✅ Data cleaned")
    return df