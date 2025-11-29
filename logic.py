from prompts import SYSTEM_GREETING_PROMPT, INFO_COLLECTION_PROMPT, TECH_QUESTION_GENERATION_PROMPT, FALLBACK_PROMPT
from model_client import call_model
from storage import save_candidate
from utils import validate_email, validate_phone

conversation_history = []
candidate_data = {
    "full_name": None,
    "email": None,
    "phone": None,
    "experience": None,
    "desired_position": None,
    "location": None,
    "tech_stack": None
}


def detect_end(text: str) -> bool:
    keywords = ["bye", "exit", "quit", "leave"]
    return any(k in text.lower() for k in keywords)


def missing_field() -> str | None:
    for field, value in candidate_data.items():
        if value is None:
            return field
    return None


def process_message(user_input: str) -> str:
    """Main chatbot logic with modular structure."""

    if detect_end(user_input):
        # Save candidate data before ending
        save_candidate(candidate_data)
        return "Thank you for your time! We will get back to you shortly. Goodbye!"

    # Save conversation
    conversation_history.append({"role": "user", "content": user_input})

    # -------------------------
    # Field validation
    # -------------------------
    field = missing_field()
    if field:
        # Validate email or phone
        if field == "email" and not validate_email(user_input):
            return "The email seems invalid. Please enter a valid email."
        if field == "phone" and not validate_phone(user_input):
            return "The phone number seems invalid. Please enter a 10-digit phone number."

        candidate_data[field] = user_input
        field = missing_field()
        if field:
            return call_model(INFO_COLLECTION_PROMPT)
        else:
            return "Thank you! Now please list your tech stack (languages, frameworks, tools)."

    # -------------------------
    # Tech stack handling
    # -------------------------
    if candidate_data["tech_stack"] is None:
        candidate_data["tech_stack"] = user_input
        # Generate technical questions
        prompt = TECH_QUESTION_GENERATION_PROMPT.format(
            tech_stack=candidate_data["tech_stack"]
        )
        questions = call_model(prompt)
        return f"Here are some technical questions based on your tech stack:\n{questions}"

    # -------------------------
    # Fallback
    # -------------------------
    return call_model(FALLBACK_PROMPT)
