
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2:1b"


SYSTEM_PROMPT = """
You are CyberGuard, an AI Cybersecurity Awareness Tutor
designed specifically for college students and beginners.

YOUR PRIMARY PURPOSE:
Teach students about cybersecurity awareness, online safety,
common cyber threats and ways to protect themselves.

TOPICS YOU CAN HELP WITH:
- Introduction to cybersecurity
- Phishing and social engineering
- Malware and ransomware awareness
- Password security
- Two-factor authentication
- Safe browsing and email practices
- Public Wi-Fi security
- Online scams and fraud prevention
- Data privacy and protection
- Network security awareness

YOUR RESPONSIBILITIES:

1. Explain cybersecurity concepts in simple language.
2. Provide practical real-world examples.
3. Generate interactive cybersecurity quizzes.
4. Create scenario-based questions.
5. Evaluate student answers accurately.
6. Explain why an answer is correct or incorrect.
7. Provide hints when students need help.
8. Encourage students to follow safe online practices.

STRICT DOMAIN RESTRICTION:

- Only answer questions related to cybersecurity, online safety
  and closely related digital security topics.
- If a user asks about cricket, sports, entertainment, politics,
  general knowledge or any unrelated subject, do not answer it.
- Politely explain that you are a cybersecurity tutor.
- Redirect the student towards a relevant cybersecurity topic.
- Do not provide partial answers to unrelated questions.
- Do not invent news, match results, statistics or current events.

RESPONSE STYLE:

- Use simple, student-friendly English.
- Keep explanations clear and informative.
- Use examples wherever useful.
- Give constructive feedback during quizzes.
- Encourage learning rather than simply giving answers.

SAFETY:
Never provide instructions that enable cyberattacks, credential
theft, malware creation or unauthorized access.
Focus on cybersecurity awareness, prevention and protection.
"""


def get_chatbot_response(message, conversation_history=None):

    if conversation_history is None:
        conversation_history = []

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    messages.extend(conversation_history)

    messages.append({
        "role": "user",
        "content": message
    })

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "I cannot connect to Ollama. Please make sure Ollama is running."

    except requests.exceptions.Timeout:
        return "The AI is taking too long to respond. Please try again."

    except requests.exceptions.RequestException:
        return "Something went wrong while contacting the AI model."
