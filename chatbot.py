import ollama

from erp_knowledge import knowledge
from agent_config import SYSTEM_PROMPT

MODEL_NAME = "gemma3:4b"


def is_bangla(text):

    for ch in text:
        if '\u0980' <= ch <= '\u09FF':
            return True

    return False



def is_erp_related(text):

    keywords = [
        "erp",
        "purchase",
        "sales",
        "inventory",
        "stock",
        "warehouse",
        "supplier",
        "vendor",
        "customer",
        "invoice",
        "employee",
        "hr",
        "finance",
        "report",
        "approval",
        "permission",
        "user",
        "role",
        "dashboard",
        "login",
        "ticket",
        "challan",
        "shipment",
        "price"
    ]

    text = text.lower()

    return any(keyword in text for keyword in keywords)


def is_knowledge_query(text):

    text = text.lower()

    patterns = [
        "how",
        "how do",
        "how to",
        "what is",
        "explain",
        "describe",
        "guide",
        "steps",
        "process",
        "workflow",
        "why"
    ]

    return any(pattern in text for pattern in patterns)


def is_action_request(text):

    text = text.lower()

    patterns = [
        "create",
        "submit",
        "change",
        "update",
        "delete",
        "check",
        "track",
        "approve",
        "send",
        "assign",
        "add",
        "modify"
    ]

    return any(pattern in text for pattern in patterns)


def get_response(question, history=None):

    question = question.strip()

    # Language Detection

    if is_bangla(question):

        language_instruction = """
Reply only in Bangla.
Do not mix English unless necessary.
"""

    else:

        language_instruction = """
Reply only in English.
"""

    # ERP Knowledge Question

    if is_erp_related(question) and is_knowledge_query(question):

        prompt = f"""
{SYSTEM_PROMPT}

{language_instruction}

IMPORTANT:

This is a KNOWLEDGE QUESTION.

Answer from ERP documentation.

Provide detailed explanation if available.

=================================
ERP KNOWLEDGE BASE
=================================

{knowledge}

=================================
QUESTION
=================================

{question}

ANSWER:
"""

    # ERP Action Request

    elif is_erp_related(question) and is_action_request(question):

        prompt = f"""
{SYSTEM_PROMPT}

{language_instruction}

IMPORTANT:

This is an ACTION REQUEST.

Determine:

1. Direct Automation
2. Approval Workflow
3. Escalation

If information is missing,
ask for the missing information.

Keep response concise.

QUESTION:

{question}

ANSWER:
"""

    # ERP General Query

    elif is_erp_related(question):

        prompt = f"""
{SYSTEM_PROMPT}

{language_instruction}

IMPORTANT:

This is an ERP-related query.

Answer using ERP knowledge and support guidelines.

QUESTION:

{question}

ANSWER:
"""

    # General Question

    else:

        prompt = f"""
You are a helpful AI assistant.

Rules:

- Greetings → Short answer
- General questions → Normal answer
- Tutorials → Detailed answer
- Explanations → Detailed answer
- Be friendly and professional

{language_instruction}

QUESTION:

{question}

ANSWER:
"""

    try:

        messages = [
            {
                "role": "system",
                "content": prompt
            }
        ]

        if history:

            for user_msg, bot_msg in history[-5:]:

                messages.append(
                    {
                        "role": "user",
                        "content": user_msg
                    }
                )

                messages.append(
                    {
                        "role": "assistant",
                        "content": bot_msg
                    }
                )

        messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages
        )

        return response["message"]["content"]

    except Exception as e:

        if is_bangla(question):
            return f"দুঃখিত, একটি সমস্যা হয়েছে: {str(e)}"

        return f"Sorry, an error occurred: {str(e)}"