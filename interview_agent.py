import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_ai(prompt):

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text


def generate_question(role, topic):

    prompt = f"""
    You are a professional interviewer.

    Job role: {role}
    Interview topic: {topic}

    Ask one simple and useful interview question.
    Do not give the answer.
    """

    return ask_ai(prompt)


def evaluate_answer(question, answer):

    prompt = f"""
    You are a friendly technical interviewer.

    Question: {question}
    Candidate answer: {answer}

    Evaluate the candidate.

    Give:
    1. Score out of 10
    2. What was correct
    3. What was missing
    4. How to improve
    5. A better sample answer

    Use simple English.
    Be fair and encouraging.
    """

    return ask_ai(prompt)