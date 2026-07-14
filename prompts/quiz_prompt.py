def quiz_prompt(context, num_questions, difficulty, question_type):

    prompt = f"""
You are an AI Quiz Generator.

Use ONLY the information provided in the context.

Context:
{context}

Generate exactly {num_questions} {difficulty} level {question_type} questions.

Rules:

1. Use ONLY the context.
2. Return ONLY valid JSON.
3. Do NOT use markdown.
4. Do NOT wrap response inside ```json.
5. Keep explanations under 30 words.
6. MCQ must contain exactly 4 options.
7. One correct answer only.

JSON Format:

{{
  "quiz":[
    {{
      "question":"",
      "options":[
        "",
        "",
        "",
        ""
      ],
      "answer":"",
      "explanation":""
    }}
  ]
}}

"""

    return prompt