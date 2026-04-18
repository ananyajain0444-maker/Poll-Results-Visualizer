import pandas as pd

def analyze_data(df):
    print("📊 Performing analysis...")

    counts = df['Preferred Tool'].value_counts()
    percentage = (counts / len(df)) * 100

    summary = pd.DataFrame({
        "Count": counts,
        "Percentage": percentage
    })

    return summary