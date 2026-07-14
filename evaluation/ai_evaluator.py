from llm.openrouter import OpenRouterLLM
from prompts.evaluation_prompt import evaluation_prompt


class AIEvaluator:

    def __init__(self):

        self.llm = OpenRouterLLM()

    def explain(
        self,
        question,
        correct_answer,
        user_answer,
        context
    ):

        prompt = evaluation_prompt(
            question=question,
            correct_answer=correct_answer,
            user_answer=user_answer,
            context=context
        )

        explanation = self.llm.generate(prompt)

        return explanation