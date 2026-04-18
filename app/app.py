import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.title("📊 Poll Results Visualizer")

df = pd.read_csv("data/processed/cleaned_poll_data.csv")

# Filter
tools = st.sidebar.multiselect(
    "Select Tools",
    df['Preferred Tool'].unique(),
    default=df['Preferred Tool'].unique()
)

filtered = df[df['Preferred Tool'].isin(tools)]

# Show data
if st.checkbox("Show Data"):
    st.dataframe(filtered)

# Bar chart
st.subheader("Tool Preference")
st.bar_chart(filtered['Preferred Tool'].value_counts())

# Histogram
st.subheader("Satisfaction Distribution")
fig, ax = plt.subplots()
sns.histplot(filtered['Satisfaction'], bins=5, ax=ax)
st.pyplot(fig)

# Wordcloud
st.subheader("Feedback WordCloud")
text = " ".join(filtered['Feedback'].astype(str))
wc = WordCloud().generate(text)

fig_wc, ax_wc = plt.subplots()
ax_wc.imshow(wc)
ax_wc.axis("off")
st.pyplot(fig_wc)