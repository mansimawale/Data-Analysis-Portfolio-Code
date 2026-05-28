import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

sns.set_style("darkgrid")

def bar_chart(data, x, y, title, filename):

    plt.figure(figsize=(10,6))

    sns.barplot(x=x, y=y, data=data)

    plt.title(title)

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(f"visualizations/{filename}")

    plt.close()

def line_chart(data, x, y, title, filename):

    plt.figure(figsize=(10,6))

    sns.lineplot(x=x, y=y, data=data)

    plt.title(title)

    plt.tight_layout()

    plt.savefig(f"visualizations/{filename}")

    plt.close()

def heatmap(df, title, filename):

    plt.figure(figsize=(10,8))

    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")

    plt.title(title)

    plt.tight_layout()

    plt.savefig(f"visualizations/{filename}")

    plt.close()

def interactive_chart(data, x, y, title):

    fig = px.scatter(data, x=x, y=y, title=title)

    fig.show()
