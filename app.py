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


# ==========================
# SESSION STATE
# ==========================

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "context" not in st.session_state:
    st.session_state.context = None

if "generated" not in st.session_state:
    st.session_state.generated = False



# ==========================
# INPUT
# ==========================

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
    1,
    10,
    5
)


difficulty = st.selectbox(
    "🎯 Difficulty",
    [
        "easy",
        "medium",
        "hard"
    ]
)


question_type = st.selectbox(
    "❓ Question Type",
    [
        "MCQ",
        "TrueFalse",
        "Short"
    ]
)



# ==========================
# GENERATE BUTTON
# ==========================

if st.button(
    "🚀 Generate Quiz",
    use_container_width=True
):


    if uploaded_file is None:

        st.error(
            "Please upload document"
        )

        st.stop()



    if topic.strip() == "":

        st.error(
            "Please enter topic"
        )

        st.stop()



    os.makedirs(
        "data",
        exist_ok=True
    )


    file_path = os.path.join(
        "data",
        uploaded_file.name
    )


    with open(
        file_path,
        "wb"
    ) as f:

        f.write(
            uploaded_file.getbuffer()
        )



    with st.spinner(
        "Generating Quiz..."
    ):


        pipeline = QuizPipeline()


        result = pipeline.generate(

            document_name=uploaded_file.name,

            query=topic,

            num_questions=num_questions,

            difficulty=difficulty,

            question_type=question_type

        )



    if result is None:

        st.error(
            "Quiz Generation Failed"
        )

        st.stop()



    st.session_state.quiz = result["quiz"]

    st.session_state.context = result["context"]

    st.session_state.generated = True



    st.success(
        "✅ Quiz Generated"
    )




# ==========================
# DISPLAY QUIZ
# ==========================


if st.session_state.generated:


    st.markdown("---")

    st.header(
        "📝 Generated Quiz"
    )


    quiz = st.session_state.quiz


    answers = []



    for index, question in enumerate(
        quiz["quiz"]
    ):


        st.subheader(
            f"Question {index+1}"
        )


        selected = st.radio(

            question["question"],

            question["options"],

            key=f"q_{index}"

        )


        answers.append(
            selected
        )



    st.session_state.answers = answers



    st.markdown("---")



    # ==========================
    # SUBMIT BUTTON
    # ==========================


    if st.button(
        "✅ Submit Quiz",
        use_container_width=True
    ):


        st.write(
            "Checking answers..."
        )


        evaluator = QuizEvaluator()



        evaluation = evaluator.evaluate(

            st.session_state.quiz,

            st.session_state.answers

        )



        st.header(
            "📊 Result"
        )


        st.success(

            f"Score : {evaluation['score']} / {evaluation['total']}"

        )


        st.info(

            f"Percentage : {evaluation['percentage']}%"

        )



        st.header(
            "📝 Detailed Report"
        )



        ai = AIEvaluator()



        for item in evaluation["results"]:


            st.divider()



            st.subheader(
                item["question"]
            )


            st.write(
                "Your Answer:",
                item["your_answer"]
            )


            st.write(
                "Correct Answer:",
                item["correct_answer"]
            )



            if item["status"] == "Correct":

                st.success(
                    "✅ Correct"
                )

            else:

                st.error(
                    "❌ Wrong"
                )



            st.write(
                item["explanation"]
            )



            with st.spinner(
                "AI Explanation..."
            ):


                response = ai.explain(

                    question=item["question"],

                    correct_answer=item["correct_answer"],

                    user_answer=item["your_answer"],

                    context=st.session_state.context

                )


            st.info(
                response
            )



        st.balloons()