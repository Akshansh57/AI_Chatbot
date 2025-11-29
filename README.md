# AI_Chatbot - AI Hiring Assistant

AI_Chatbot is an AI-powered chatbot for tech recruitment agencies.  
It helps gather candidate information and generates technical questions based on the candidate's tech stack.

## Features
- Collect candidate details (name, email, phone, experience, location, tech stack)
- Generate 3–5 technical questions based on the declared tech stack
- Maintain conversation context
- Graceful conversation ending
- Simple web UI using Streamlit

## Installation
1. Clone the repo:

git clone https://github.com/yourusername/AI_Chatbot.git

2. Navigate to the folder:

cd AI_Chatbot

3. Create a virtual environment:

python -m venv venv
venv\Scripts\activate

4. Install dependencies:

pip install -r requirements.txt


## Configuration
1. Create a `.env` file with your OpenAI API key:

OPENAI_API_KEY=your_key_here
MODEL=gpt-4o-mini


## Usage
Run the app locally:


## Folder Structure
AI_Chatbot/
├── app.py
├── logic.py
├── prompts.py
├── utils.py
├── model_client.py
├── storage.py
├── requirements.txt
├── .env
├── .gitignore


## Notes
- Candidate data is stored locally in `candidate_data.json` (simulated).  
- All sensitive data (API keys) must be stored in `.env`.
