import ollama
from erp_knowledge import knowledge

MODEL_NAME = "gemma3:4b"


def is_bangla(text):
    for ch in text:
        if '\u0980' <= ch <= '\u09FF':
            return True
    return False


def is_erp_related(text):
    """
    Simple keyword-based ERP detection
    """
    keywords = [
        "user", "sales", "purchase", "inventory", "hr",
        "finance", "report", "invoice", "stock",
        "employee", "order", "pr", "dashboard", "login"
    ]

    text_lower = text.lower()

    for word in keywords:
        if word in text_lower:
            return True

    return False


def get_response(question):

    question = question.strip()

    # Detect language
    lang_instruction = "Answer in Bangla." if is_bangla(question) else "Answer in English."

    # Detect ERP or general question
    if is_erp_related(question):

        context = f"""
You are an ERP Training Assistant.

Rules:
- Use ONLY ERP documentation
- Step-by-step answer
- If not found, say: Not available in ERP docs

{lang_instruction}

ERP DOCUMENTATION:
{knowledge}

QUESTION:
{question}

Answer:
"""

    else:

        context = f"""
You are a helpful AI assistant.

Rules:
- Answer normally using general knowledge
- Be friendly and clear
- Follow language instruction

{lang_instruction}

QUESTION:
{question}

Answer:
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": context
            }
        ]
    )

    return response["message"]["content"]