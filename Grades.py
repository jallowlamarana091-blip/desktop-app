def average (scores):
    """Return the average of a list of scores """

    return sum(scores) / len(scores)

def letter_grade(score):
    """Return the letter grade for one score"""

    if score > 80:
     return "A"

    elif score >70:
       return "B"
    elif score > 60:
       return "C"
    elif score > 50:
       return "D"

    else:
       return "F"