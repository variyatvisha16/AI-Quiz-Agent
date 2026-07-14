from openai import OpenAI

from config.settings import settings
from utils.logger import logger


class OpenRouterLLM:

    def __init__(self):

        self.client = OpenAI(
            api_key=settings.OPENROUTER_API_KEY,
            base_url=settings.OPENROUTER_BASE_URL
        )

        self.model = settings.MODEL_NAME

        logger.info("OpenRouter Model Loaded")

    def generate(self, prompt: str):

        response = self.client.chat.completions.create(

            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.3,
            max_tokens=1200

        )

        return response.choices[0].message.content