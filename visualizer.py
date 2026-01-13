import matplotlib.pyplot as plt
import seaborn as sns 

def plot_scoreboard(user, matches):
    names = [f"{duo[0]} vs {duo[1]}" for (duo, score, perc) in matches]
    scores = [score for (duo, score, perc) in matches]

    sorted_pairs = sorted(zip(names, scores), key=lambda x: x[1], reverse=True)
    names, scores = zip(*sorted_pairs) if sorted_pairs else ([], [])

    plt.figure(figsize=(8, 5))
    sns.barplot(x=list(names), y=list(scores), hue=list(names), palette="Blues", legend=False)

    plt.title(f"Compatibility Scoreboard for {user.name}")
    plt.xlabel("Matches")
    plt.ylabel("Scores")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.show()





def Plot_Score_Percentage(matches):
    for duo, score, percentage in matches:
        plt.figure(figsize=(5, 5))

        
        plt.pie(
            [percentage, 100 - percentage],
            labels=[f"{duo[0]} and {duo[1]}", ""],
            colors=["#4C72B0", "#DDDDDD"],
            autopct="%.1f%%",
            radius=1.5
        )

        
        plt.pie([1], colors=["black"], radius=1)

        # Text in the center
        plt.text(
            0, 0,
            f"{percentage}%",
            ha="center", va="center",
            color="white",
            fontsize=14, fontweight="bold"
        )

        # Title
        plt.title(f"Compatibility for {duo[0]} and {duo[1]}")

        plt.tight_layout()
        plt.show()


