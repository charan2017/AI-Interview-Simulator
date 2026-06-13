def evaluate_answer(answer, keywords):

    score = 0

    answer = answer.lower()

    for keyword in keywords:

        if keyword in answer:
            score += 2

    return min(score, 10)