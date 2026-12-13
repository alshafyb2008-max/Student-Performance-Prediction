import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
import seaborn as sns




def numerical_analysis(df):

    print("\n========== NUMERICAL ANALYSIS ==========")

    # Select numerical columns only
    numerical_df = df.select_dtypes(include="number")

    print("\nStatistical Summary:")
    print(numerical_df.describe())

    print("\nCorrelation with Final Score:")
    correlation = numerical_df.corr()["final_score"]

    print(correlation.sort_values(ascending=False))

def correlation_heatmap(df):

    numerical_df = df.select_dtypes(include="number")

    plt.figure(figsize=(10, 7))

    sns.heatmap(
        numerical_df.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("correlation_heatmap.png")

def study_hours_vs_score(df):

    plt.figure(figsize=(9, 6))

    sns.scatterplot(
        data=df,
        x="study_hours_per_day",
        y="final_score"
    )

    plt.title("Study Hours vs Final Score")
    plt.xlabel("Study Hours Per Day")
    plt.ylabel("Final Score")

    plt.tight_layout()
    plt.savefig("correlation_heatmap.png")

def final_score_distribution(df):

    plt.figure(figsize=(9, 6))

    sns.histplot(
        data=df,
        x="final_score",
        bins=20,
        kde=True
    )

    plt.title("Final Score Distribution")
    plt.xlabel("Final Score")
    plt.ylabel("Number of Students")

    plt.tight_layout()
    plt.savefig("final_score_distribution.png")
    plt.close()

def categorical_analysis(df):

    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Study Method
    sns.boxplot(
        data=df,
        x="study_method",
        y="final_score",
        ax=axes[0]
    )

    axes[0].set_title("Study Method vs Final Score")
    axes[0].set_xlabel("Study Method")
    axes[0].set_ylabel("Final Score")
    axes[0].tick_params(axis="x", rotation=15)

    # Internet Access
    sns.boxplot(
        data=df,
        x="internet_access",
        y="final_score",
        ax=axes[1]
    )

    axes[1].set_title("Internet Access vs Final Score")
    axes[1].set_xlabel("Internet Access")
    axes[1].set_ylabel("Final Score")

    plt.tight_layout()
    plt.savefig("categorical_analysis.png")
    plt.close()

    plt.figure(figsize=(10, 6))

    sns.boxplot(
        data=df,
        x="study_method",
        y="final_score"
    )

    plt.title("Study Method vs Final Score")
    plt.xlabel("Study Method")
    plt.ylabel("Final Score")
    plt.xticks(rotation=15)

    plt.tight_layout()
    plt.savefig("study_method_vs_score.png")
    plt.close()