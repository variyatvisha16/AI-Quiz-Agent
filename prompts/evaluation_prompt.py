def evaluation_prompt(
    question,
    correct_answer,
    user_answer,
    context
):

    return f"""
You are an AI Tutor.

Use ONLY the given context.

Context:
{context}

Question:
{question}

Correct Answer:
{correct_answer}

User Answer:
{user_answer}

Explain:

1. Why the correct answer is correct.
2. If the user answer is wrong, explain why.
3. Mention the concept from the document.
4. Keep explanation below 80 words.

Return only plain text.
"""