from services.ai_service import get_project_data


def answer_question(llm, user_id, question):

    data = get_project_data(user_id)

    classes = data["classes"]
    assignments = data["assignments"]
    exams = data["exams"]

    context = f"""
You are a My Twin AI Assistant.

Student Data:

Classes:
{classes}

Assignments:
{assignments}

Exams:
{exams}

User Question:
{question}

Rules:
- Give short, clear answers
- If user asks about free time, analyze schedule logically
- If user asks deadlines, check assignments/exams
- If no data available, say "No records found"
"""

    response = llm.invoke(context)
    return response.content
