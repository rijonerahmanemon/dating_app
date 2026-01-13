import pandas as pd
from models import User

def load_user_from_csv(filename):
    users = []
    df = pd.read_csv(filename)

    for _, row in df.iterrows():

        interests = row["interests"].split(";") if isinstance(row["interests"], str) else []

        user = User(
            row["user_id"],
            row["name"],
            row["age"],
            row["gender"],
            row["department"],
            interests,
            row["location"],
            row["bio"]
            
        )
        users.append(user)
    return users


def save_users_to_csv(users, filename):

    data = [user.__dict__ for user in users]
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
