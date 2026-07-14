
import os
import streamlit as st

from quiz.pipeline import QuizPipeline
from evaluation.evaluator import QuizEvaluator
from evaluation.ai_evaluator import AIEvaluator


st.set_page_config(
    page_title="AI Quiz Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Quiz Generation Agent")

st.markdown("---")

uploaded_file = st.file_uploader(
    "📄 Upload Document",
    type=["pdf", "docx", "pptx", "txt"]
)

topic = st.text_input(
    "📝 Quiz Topic",
    placeholder="Example: Functions"
)

num_questions = st.slider(
    "📌 Number of Questions",
    min_value=1,
    max_value=10,
    value=5
)

difficulty = st.selectbox(
    "🎯 Difficulty",
    ["easy", "medium", "hard"]
)

question_type = st.selectbox(
    "❓ Question Type",
    ["MCQ", "TrueFalse", "Short"]
)

generate = st.button(
    "🚀 Generate Quiz",
    use_container_width=True
)

if generate:

    if uploaded_file is None:
        st.error("Please upload a document.")
        st.stop()

    if topic == "":
        st.error("Please enter a topic.")
        st.stop()

    os.makedirs("data", exist_ok=True)

    file_path = os.path.join(
        "data",
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ Document Uploaded Successfully")

    with st.spinner("Generating Quiz..."):

        pipeline = QuizPipeline()

        result = pipeline.generate(
            document_name=uploaded_file.name,
            query=topic,
            num_questions=num_questions,
            difficulty=difficulty,
            question_type=question_type
        )

    if result is None:

        st.error("Quiz Generation Failed")
        st.stop()

    quiz = result["quiz"]
    context = result["context"]

    st.session_state["quiz"] = quiz
    st.session_state["context"] = context
    st.session_state["generated"] = True

    st.markdown("---")
    st.header("📝 Generated Quiz")

    questions = quiz["quiz"]

    user_answers = []

    for i, q in enumerate(questions, start=1):

        st.subheader(f"Question {i}")

        answer = st.radio(
            q["question"],
            q["options"],
            key=f"question_{i}"
        )

        user_answers.append(answer)

    submit = st.button(
        "✅ Submit Quiz",
        use_container_width=True
    )

    if submit:
 
        evaluator = QuizEvaluator()

        result = evaluator.evaluate(
            quiz,
            user_answers
        )

        st.markdown("---")
        st.header("📊 Quiz Result")

        st.success(
            f"✅ Score : {result['score']} / {result['total']}"
        )

        st.info(
            f"📈 Percentage : {result['percentage']}%"
        )

        ai = AIEvaluator()

        st.markdown("---")
        st.header("📝 Detailed Report")

        for item in result["results"]:

            with st.container():

                st.subheader(item["question"])

                st.write(
                    f"**Your Answer:** {item['your_answer']}"
                )

                st.write(
                    f"**Correct Answer:** {item['correct_answer']}"
                )

                if item["status"] == "Correct":
                    st.success("✅ Correct")
                else:
                    st.error("❌ Wrong")

                st.write(
                    f"**Explanation:** {item['explanation']}"
                )

                with st.spinner("Generating AI Explanation..."):

                    ai_response = ai.explain(
                        question=item["question"],
                        correct_answer=item["correct_answer"],
                        user_answer=item["your_answer"],
                        context=context
                    )

                st.info(ai_response)

                st.divider()

        st.balloons()

