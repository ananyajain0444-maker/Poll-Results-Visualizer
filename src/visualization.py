import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

def create_visualizations(df):
    print("📸 Generating visualizations...")

    # Bar Chart
    plt.figure()
    sns.countplot(x='Preferred Tool', data=df)
    plt.title("Tool Preference")
    plt.savefig("images/bar_chart.png")

    # Pie Chart
    plt.figure()
    df['Preferred Tool'].value_counts().plot.pie(autopct='%1.1f%%')
    plt.title("Vote Share")
    plt.savefig("images/pie_chart.png")

    # Region-wise Chart
    plt.figure()
    sns.countplot(x='Region', hue='Preferred Tool', data=df)
    plt.title("Region-wise Preference")
    plt.savefig("images/region_chart.png")

    # WordCloud
    text = " ".join(df['Feedback'].astype(str))
    wc = WordCloud().generate(text)

    plt.figure()
    plt.imshow(wc)
    plt.axis("off")
    plt.savefig("images/wordcloud.png")

    print("✅ Images saved in /images/")