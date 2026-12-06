from src.chains.explanation_chain import explanation_chain
from src.chains.summary_chain import summary_chain
from src.chains.quiz_chain import quiz_chain


def generate_study_material(topic: str):

    # Step 1: Generate explanation
    explanation = explanation_chain.invoke({
        "topic": topic
    })

    # Step 2: Generate summary using explanation
    summary = summary_chain.invoke({
        "content": explanation
    })

    # Step 3: Generate quiz using explanation
    quiz = quiz_chain.invoke({
        "content": explanation
    })

    return {
        "topic": topic,
        "explanation": explanation,
        "summary": summary,
        "quiz": quiz
    }