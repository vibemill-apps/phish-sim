import os

from openai import OpenAI


def generate_phishing_email(user_text: str, system_prompt: str) -> str:
    """
    Calls OpenAI GPT-4o-mini with the system prompt and user description.
    Returns the generated email or an error string.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "Error: OPENAI_API_KEY is not set. Please set this environment variable "
            "in your Space's secrets to enable inference."
        )

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            temperature=0.8,
            max_tokens=1024,
        )
        return response.choices[0].message.content
    except Exception as e:
        # Return a user-friendly error message, no traceback
        return f"An error occurred while generating the email: {str(e)}"
