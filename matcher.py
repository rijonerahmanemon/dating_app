def calculate_compatibility_score(user1, user2):
    score = 0
    
    if (user1.gender == "Male" and user2.gender == "Female") or (user2.gender == "Male" and user1.gender == "Female"):
        
        if user1.age == user2.age:
            score += 1
        elif abs(user1.age - user2.age) <= 3:
            score += 1

        if user1.location == user2.location:
            score += 1

        if user1.department == user2.department:
            score += 1

        for interest in user1.interests:
            if interest in user2.interests:
                score += 3

    return max(0, score) 


def score_to_string(user1, user2):
    score = calculate_compatibility_score(user1, user2)
    if score == 0:
        return "💔 No connection"
    elif 1 <= score <= 3:
        return "🕰️ Low spark – just starting out"
    elif 4 <= score <= 6:
        return "💕 Medium compatibility – some chemistry here!"
    elif 7 <= score <= 9:
        return "❤️ High connection – strong vibes!"
    elif score >= 10:
        return "💫 Perfect spark ✨ True love potential!"


def make_match_tuple(user1, user2):
    score = calculate_compatibility_score(user1, user2)
    duo = (user1.name, user2.name)
    percentage = max(0, min(100, score * 10))
    return (duo, score, percentage)


def top_matches(user, users):
    matches = []
    for other_user in users:
        if other_user != user:
            duo, score, perc = make_match_tuple(user, other_user)
            matches.append((duo, score, perc))
            print(f"{duo[0]} vs {duo[1]} | Score={score} | {perc}% ")

    # sort by score descending
    matches.sort(key=lambda x: x[1], reverse=True)
    return matches


