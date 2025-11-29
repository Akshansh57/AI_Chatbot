from storage import save_candidate
from utils import validate_email, validate_phone
from prompts import TECH_QUESTION_GENERATION_PROMPT, FALLBACK_PROMPT
from model_client import call_model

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

last_asked_field = None
tech_questions_generated = False
conversation_completed = False  # <-- Track if conversation has ended

def detect_end(text: str) -> bool:
    return any(k in text.lower() for k in ["bye", "exit", "quit", "leave"])

def missing_field() -> str | None:
    for field, value in candidate_data.items():
        if value is None:
            return field
    return None

def get_greeting() -> str:
    greeting = (
        "Hello! Welcome to TalentScout. I'm here to help you with your application today.\n"
        "Could you please provide the following information?"
    )
    conversation_history.append({"role": "assistant", "content": greeting})
    return greeting

def get_field_question(field: str) -> str:
    questions = {
        "full_name": "Could you please provide your full name?",
        "email": "Great! Could you please provide your email address?",
        "phone": "Thank you! Could you please provide your phone number?",
        "experience": "How many years of experience do you have?",
        "desired_position": "What is your desired position?",
        "location": "Where are you currently located?",
        "tech_stack": "Finally, please list your tech stack (languages, frameworks, tools)."
    }
    return questions.get(field, "Please provide the information.")

def get_closing_message() -> str:
    """Return a polite ending message and mark conversation completed."""
    global conversation_completed
    conversation_completed = True
    save_candidate(candidate_data)
    return (
        "Thank you for providing all your information! We appreciate your time.\n"
        "Our recruitment team will review your profile and get back to you shortly.\n"
        "Have a great day!"
    )

def process_message(user_input: str) -> str:
    """Main chatbot logic with graceful ending."""
    global last_asked_field, tech_questions_generated, conversation_completed

    # If conversation already completed
    if conversation_completed:
        return "Our conversation has already ended. Thank you!"

    # Exit detection
    if detect_end(user_input):
        save_candidate(candidate_data)
        conversation_completed = True
        return "Thank you! We will reach out to you soon. Goodbye!"

    # Store user input
    conversation_history.append({"role": "user", "content": user_input})

    # Handle response to last asked field
    if last_asked_field:
        if last_asked_field == "email" and not validate_email(user_input):
            return "The email seems invalid. Please enter a valid email."
        if last_asked_field == "phone" and not validate_phone(user_input):
            return "The phone number seems invalid. Please enter a valid 10-digit number."

        candidate_data[last_asked_field] = user_input
        last_asked_field = None

    # Determine next missing field
    field = missing_field()
    if field:
        last_asked_field = field
        return get_field_question(field)

    # Tech stack handling
    if not tech_questions_generated:
        tech_questions_generated = True
        prompt = TECH_QUESTION_GENERATION_PROMPT.format(
            tech_stack=candidate_data["tech_stack"]
        )
        questions = call_model(prompt)
        return f"Here are your technical questions based on your tech stack:\n\n{questions}\n\n" \
               f"Please answer them to the best of your ability, following which the conversation will conclude."

    # If everything is done, gracefully end
    if all(candidate_data.values()) and tech_questions_generated:
        return get_closing_message()

    # Fallback
    return call_model(FALLBACK_PROMPT)
