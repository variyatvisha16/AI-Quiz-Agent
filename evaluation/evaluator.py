class QuizEvaluator:

    def evaluate(self, quiz, user_answers):

        total = len(quiz["quiz"])

        score = 0

        results = []

        for i, question in enumerate(quiz["quiz"]):

            correct = question["answer"]

            user = user_answers[i]

            if user.strip().lower() == correct.strip().lower():

                score += 1

                status = "Correct"

            else:

                status = "Wrong"

            results.append(
                {
                    "question": question["question"],
                    "your_answer": user,
                    "correct_answer": correct,
                    "status": status,
                    "explanation": question["explanation"]
                }
            )

        percentage = round((score / total) * 100, 2)

        return {
            "score": score,
            "total": total,
            "percentage": percentage,
            "results": results
        }