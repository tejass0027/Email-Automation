
import os
import sys
import smtplib
import ssl
from email.message import EmailMessage
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env file
load_dotenv()

# ==========================================
# 1. SETUP & VALIDATION
# ==========================================
def validate_credentials():
    """Ensure all required environment variables are set."""
    email_user = os.getenv("EMAIL_USER")
    email_pass = os.getenv("EMAIL_PASS")
    google_api_key = os.getenv("GOOGLE_API_KEY")

    if not email_user or not email_pass:
        print("[Error] Missing EMAIL_USER or EMAIL_PASS in your .env file.")
        print("Please check your configuration.")
        sys.exit(1)
        
    if not google_api_key:
        print("[Error] Missing GOOGLE_API_KEY in your .env file.")
        print("Please obtain a key from Google AI Studio and add it.")
        sys.exit(1)

    # The Google GenAI SDK automatically looks for GEMINI_API_KEY.
    # We bridge GOOGLE_API_KEY over to make it seamless.
    os.environ["GEMINI_API_KEY"] = google_api_key
    return email_user, email_pass

# ==========================================
# 2. GEMINI EMAIL GENERATION
# ==========================================
def generate_email_draft(recipient_name: str, subject: str, instructions: str) -> str:
    """Uses Gemini to draft a professional email matching the context."""
    print("\nDrafting email with Gemini AI...")
    
    # Initialize the Gemini Client
    client = genai.Client()
    
    system_instruction = (
        "You are an elegant and concise executive assistant. Your goal is to draft "
        "professional emails. Respond only with the body of the email. Do not include "
        "any extra markdown formatting like '```html' wrappers, and do not write "
        "subject lines or metadata. Use placeholders like [Your Name] if necessary."
    )
    
    prompt = (
        f"Recipient: {recipient_name}\n"
        f"Subject: {subject}\n"
        f"Instructions: {instructions}\n\n"
        f"Draft the email body now:"
    )
    
    try:
        # Using the fast and capable gemini-2.5-flash model
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config={"system_instruction": system_instruction}
        )
        return response.text.strip()
    except Exception as e:
        print(f"[Error] Failed to generate email from Gemini API: {e}")
        sys.exit(1)

# ==========================================
# 3. SECURE SMTP EMAIL DELIVERY
# ==========================================
def send_secure_email(sender: str, password: str, recipient: str, subject: str, body: str):
    """Sends the email using secure SSL connection over Gmail SMTP."""
    print("\nPreparing to send secure email...")
    
    # Constructing the modern EmailMessage object
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = recipient
    msg.set_content(body)

    # Gmail SSL setup
    smtp_server = "smtp.gmail.com"
    ssl_port = 465
    
    # Create an SSL Context for safety
    context = ssl.create_default_context()
    
    try:
        print(f"Connecting securely to {smtp_server}:{ssl_port}...")
        with smtplib.SMTP_SSL(smtp_server, ssl_port, context=context) as server:
            server.login(sender, password)
            print(f"Sending email to {recipient}...")
            server.send_message(msg)
            print("🎉 Email successfully sent!")
    except Exception as e:
        print(f"[Error] SMTP delivery failed: {e}")
        print("Please check your Gmail address and verify that your App Password is correct.")

# ==========================================
# 4. INTERACTIVE TERMINAL LOOP
# ==========================================
def main():
  
    
    sender_email, sender_password = validate_credentials()
    
    # Gather information via terminal inputs
    recipient = input("Enter recipient email address: ").strip()
    while not recipient or "@" not in recipient:
        recipient = input("Invalid format. Please enter a valid recipient email: ").strip()
        
    recipient_name = recipient.split('@')[0].capitalize()
    
    subject = input("Enter email subject: ").strip()
    while not subject:
        subject = input("Subject line cannot be empty. Please enter a subject: ").strip()
        
    print("\nDescribe what this email about : ")
    instructions = input("-> Instructions: ").strip()
    while not instructions:
        instructions = input("Please provide instructions for the AI: ").strip()

    # Generate draft
    draft_body = generate_email_draft(recipient_name, subject, instructions)
    
    # Print the draft for review
    print("\n" + "=" * 50)
    print("           GENERATED DRAFT PREVIEW                ")
    print("=" * 50)
    print(draft_body)
    print("=" * 50 + "\n")
    
    # Manual safety verification
    confirmation = input("Would you like to send this email? (yes/no): ").strip().lower()
    
    if confirmation in ['yes', 'y']:
        send_secure_email(sender_email, sender_password, recipient, subject, draft_body)
    else:
        print("\nEmail canceled by user. No messages were sent.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProcess canceled. Exiting...")
        sys.exit(0)
