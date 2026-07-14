from evaluation.evaluator import QuizEvaluator

quiz = {
    "quiz": [

        {
            "question": "Python is?",
            "answer": "High-level",
            "explanation": "Python is a high-level language."
        },

        {
            "question": "Python is compiled?",
            "answer": "No",
            "explanation": "Python is interpreted."
        }

    ]
}

user_answers = [

    "High-level",

    "Yes"

]

evaluator = QuizEvaluator()

result = evaluator.evaluate(
    quiz,
    user_answers
)

print(result)