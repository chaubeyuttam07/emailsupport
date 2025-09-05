from src.gmail_tools import fetch_support_emails, send_reply
from src.email_processor import EmailProcessor
from src.response_generator import ResponseGenerator
from src.database import Database

def main():
    print("Fetching emails...")
    emails = fetch_support_emails(max_results=10)
    if not emails:
        print("No support emails found.")
        return

    processor = EmailProcessor()
    responder = ResponseGenerator()
    db = Database()

    for email in emails:
        processed = processor.process_email(email)
        draft = responder.generate_response(email, processed)
        db.save_email(email, processed, draft)
        print(f"Processed: {email['subject']} | Priority: {processed['priority_label']}")

        # Auto-send urgent replies (optional)
        if processed["priority_label"] == "Urgent":
            print(f"Sending auto-reply to {email['sender']}")
            send_reply(email["sender"], email["subject"], draft)

if __name__ == "__main__":
    main()
