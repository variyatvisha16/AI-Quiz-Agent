from quiz.generator import QuizGenerator

context = """

Python is a high-level programming language.

Python supports Object-Oriented Programming.

Python is interpreted.

Python is dynamically typed.

"""

generator = QuizGenerator()

quiz = generator.generate_quiz(

    context=context,

    num_questions=3,

    difficulty="easy",

    question_type="MCQ"

)

print(quiz)