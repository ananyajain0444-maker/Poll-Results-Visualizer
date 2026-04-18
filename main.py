import pandas as pd
import numpy as np

from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.analysis import analyze_data
from src.visualization import create_visualizations
from src.utils import create_folders

# Step 1: Create folders
create_folders()

# Step 2: Generate synthetic data
print("📊 Generating synthetic dataset...")

np.random.seed(42)

data = {
    "Timestamp": pd.date_range(start="2024-01-01", periods=200, freq='H'),
    "Age Group": np.random.choice(["18-24", "25-34", "35-44"], 200),
    "Gender": np.random.choice(["Male", "Female"], 200),
    "Preferred Tool": np.random.choice(["Python", "Excel", "Power BI", "R"], 200),
    "Satisfaction": np.random.randint(1, 6, 200),
    "Feedback": np.random.choice([
        "Great tool", "Very useful", "Needs improvement",
        "Excellent", "Not bad", "Loved it"
    ], 200),
    "Region": np.random.choice(["North", "South", "East", "West"], 200)
}

df = pd.DataFrame(data)
df.to_csv("data/raw/poll_data.csv", index=False)

# Step 3: Load data
df = load_data("data/raw/poll_data.csv")

# Step 4: Clean data
df = clean_data(df)
df.to_csv("data/processed/cleaned_poll_data.csv", index=False)

# Step 5: Analyze
summary = analyze_data(df)
summary.to_csv("outputs/summary.csv")

# Step 6: Visualize
create_visualizations(df)

# Step 7: Insights
top_tool = summary.index[0]
print(f"🏆 Most preferred tool: {top_tool}")