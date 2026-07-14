
from embeddings.embedding import get_embedding_model
from retriever.retriever import Retriever
from quiz.generator import QuizGenerator


class QuizPipeline:

    def __init__(self):

        self.embeddings = get_embedding_model()

        self.retriever = Retriever(
            self.embeddings
        )

        self.generator = QuizGenerator()

    def generate(
        self,
        document_name,
        query,
        num_questions=5,
        difficulty="easy",
        question_type="MCQ"
    ):

        retrieved_docs = self.retriever.retrieve(
            query=query,
            k=5,
            document_name=document_name
        )

        context = "\n\n".join(
            doc.page_content
            for doc in retrieved_docs
        )

        quiz = self.generator.generate_quiz(
            context=context,
            num_questions=num_questions,
            difficulty=difficulty,
            question_type=question_type
        )

        return {
            "quiz": quiz,
            "context": context,
            "documents": retrieved_docs
        }
