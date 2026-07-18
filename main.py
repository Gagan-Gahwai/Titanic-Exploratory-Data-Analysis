import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(file_path):
    """Load dataset from CSV file"""

    df = pd.read_csv(file_path)

    return df

def summary_statistics(df):
    """Display summary statistics."""

    print("\n ================== SUMMARY STATISTICS====================")

    print(df.describe())

    print("\n=================MEAN================")
    print(df.mean(numeric_only=True))

    print("\n=============== MEDIAN  ================")
    print(df.median(numeric_only= True))

    print("\n================ VARIANCE =============")
    print(df.var(numeric_only= True))

    print("\n============= STANDARD DEVIATION============")
    print(df.std(numeric_only= True))



def plot_histogram(df):
    """Plot histogram of Age."""

    plt.figure(figsize=(8,5))
    sns.histplot(df["Age"], bins= 20, kde= True)

    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()

def plot_scatter(df):
    """Plot scatter graph between Age and Fare."""

    plt.figure(figsize=(8,5))

    sns.scatterplot(x="Age", y="Fare", data=df)

    plt.title("Age vs Fare")

    plt.xlabel("Age")

    plt.ylabel("Fare")

    plt.show()


def plot_boxplot(df):
    """Plot boxplot of Fare."""

    plt.figure(figsize=(8,5))

    sns.boxplot(y=df["Fare"])

    plt.title("Box Plot of Fare")

    plt.ylabel("Fare")

    plt.show()


def correlation_matrix(df):
    """Plot correlation heatmap."""

    plt.figure(figsize=(10, 6))

    correlation = df.corr(numeric_only=True)

    sns.heatmap(correlation, annot=True, cmap="coolwarm")

    plt.title("Correlation Matrix")

    plt.show()




#++++++++++ FUNCTION CALL ++++++++++++++++
def main():
    df = load_data("data/titanic.csv")

    summary_statistics(df)

    plot_histogram(df)

    plot_scatter(df)

    plot_boxplot(df)

    correlation_matrix(df)

if __name__ == "__main__":
    main()