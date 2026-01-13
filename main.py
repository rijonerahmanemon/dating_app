import os
import pandas as pd
from models import User
from data_handler import load_user_from_csv
from matcher import top_matches, score_to_string
from visualizer import plot_scoreboard, Plot_Score_Percentage

def choose_user(users, name=None, user_id=None):
    if name:
        for u in users:
            if u.name == name:
                return u
    if user_id is not None:
        for u in users:
            if str(u.user_id) == str(user_id):
                return u

    return users[0] if users else None

def main():
    csv_path = "data.csv"
    if not os.path.exists(csv_path):
        print(f"Data file not found: {csv_path}")
        return

    users = load_user_from_csv(csv_path)
    if not users:
        print("No users loaded from CSV.")
        return


    current_user = choose_user(users, name="Adnan")
    if current_user is None:
        print("Selected user not found.")
        return

    print(current_user)


    matches = top_matches(current_user, users)
    if not matches:
        print("No matches available.")
        return


    print("\nTop matches:")
    for i, (duo, score, percentage) in enumerate(matches[:5], start=1):
        verdict = score_to_string(current_user, next(u for u in users if u.name == duo[1]))
        print(f"{i}. {duo[0]} vs {duo[1]} | Score={score} | {percentage}% | {verdict}")


    try:
        plot_scoreboard(current_user, matches)
        Plot_Score_Percentage(matches[:5])  
    except Exception as e:
        print(f"Plotting error: {e}")

if __name__ == "__main__":
    main()