def positive_feedback_percentage(ratings):
    if len(ratings) == 0:
        return 0
    positive = 0
    total = 0
    for r in ratings:
        total = total + 1
        if r == 4 or r == 5:
            positive = positive + 1
    percentage = (positive / total) * 100
    return percentage

ratings = [5, 4, 3, 5, 2, 4, 1, 5]

percent = positive_feedback_percentage(ratings)

print("Positive Feedback:", str(percent) + "%")
