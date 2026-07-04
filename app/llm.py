from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def classify_email(subject: str, body: str):
    prompt = f"""
You are an email classifier.

Classify this customer email into ONE category only.only classify the email if it looks like a customer support email if its something else choose category "Others"

Categories:
- Billing
- Technical Support
- Sales
- General Inquiry
- Others
Email Subject:
{subject}

Email Body:
{body}

Return ONLY the category name.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content.strip()

def generate_reply(subject: str, body: str, category: str):
    prompt = f"""
You are a professional customer support representative.

Category:
{category}

Email Subject:
{subject}

Email Body:
{body}

Write a polite, professional customer support reply.

Do not invent company policies.
If information is missing, politely tell the customer that the support team will investigate.

Return only the reply.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content.strip()