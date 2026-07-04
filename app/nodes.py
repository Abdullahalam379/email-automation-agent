from gmail import get_unread_emails, read_email
from llm import classify_email, generate_reply
from gmail import create_draft

def print_divider():
    print("\n" + "=" * 60)

def read_email_node(state):

    print_divider()
    print("📨 Checking for unread emails...")

    service = state["service"]

    emails = get_unread_emails(service)

    if not emails:
        print("📭 No unread emails found.")
        print_divider()
        raise ValueError("No unread emails found.")

    email = read_email(service, emails[0]["id"])

    print("\n📩 New Email Detected")
    print(f"Subject : {email['subject']}")
    print(f"From    : {email['sender']}")

    print_divider()

    return {
        "email": email
    }

def classify_email_node(state):

    print("🤖 Classifying email...")

    email = state["email"]

    category = classify_email(
        email["subject"],
        email["body"]
    )

    print(f"📂 Category : {category}")

    return {
        "category": category
    }

def generate_reply_node(state):

    print("✍️ Generating AI response...")

    email = state["email"]

    reply = generate_reply(
        email["subject"],
        email["body"],
        state["category"]
    )

    print("✅ AI response generated.\n")

    return {
        "reply": reply
    }

def create_draft_node(state):

    print("📄 Creating Gmail draft...")

    create_draft(
        state["service"],
        state["email"]["sender"],
        state["email"]["subject"],
        state["reply"]
    )

    print("✅ Gmail draft created successfully!")

    print_divider()

    print("🎉 Workflow completed successfully.")

    print_divider()

    return {}

def should_reply(state):

    if state["category"] == "Others":
        print("⏭️ Email ignored (not a customer support request).")
        print_divider()
        return "ignore"

    print("✅ Customer support email detected.\n")

    return "reply"