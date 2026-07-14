from llm.openrouter import OpenRouterLLM
from prompts.quiz_prompt import quiz_prompt
from utils.json_parser import parse_json


class QuizGenerator:

    def __init__(self):
        self.llm = OpenRouterLLM()

    def generate_quiz(
        self,
        context,
        num_questions=5,
        difficulty="easy",
        question_type="MCQ"
    ):

        prompt = quiz_prompt(
            context=context,
            num_questions=num_questions,
            difficulty=difficulty,
            question_type=question_type
        )

        response = self.llm.generate(prompt)

        try:
            quiz = parse_json(response)
            return quiz

        except Exception as e:

            print("❌ Failed to Parse JSON")
            print(f"Error: {e}")

            print("\nRaw Response:\n")
            print(response)

            return None