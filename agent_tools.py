from agents import function_tool

@function_tool
def answer_academic_question(question: str) -> str:
    return f"Answer to '{question}': This is a simple response based on general knowledge."

@function_tool
def provide_study_tips(subject: str) -> str:
    tips = {
        "math": "Practice problems daily and understand the concepts.",
        "science": "Review notes and conduct small experiments.",
        "history": "Make timelines and summarize key events."
    }
    return f"Study tips for {subject}: {tips.get(subject.lower(), 'Create a study schedule and review regularly.')}"

@function_tool
def summarize_text(text: str) -> str:
    words = text.split()
    summary = " ".join(words[:10]) + "..." if len(words) > 10 else text
    return f"Summary: {summary}"