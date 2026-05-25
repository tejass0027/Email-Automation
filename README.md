# EMAIL_-AUTOMATION-


# AI Secure Email Automation System

This Python project uses Google Gemini AI to generate a professional email draft and securely send it through Gmail SMTP after user confirmation.

## Features

- Generates email content using Gemini AI
- Accepts recipient, subject, and email instructions from the terminal
- Shows the generated draft before sending
- Sends email only after manual confirmation
- Uses SSL-secured Gmail SMTP
- Loads sensitive credentials from a local `.env` file

## Requirements

Install the required Python packages:

```bash
pip install python-dotenv google-genai
```

The script also uses these built-in Python modules:

- `os`
- `smtplib`
- `ssl`
- `email.message`

## Environment Variables

Create a `.env` file in the project folder:

```env
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_gmail_app_password
GOOGLE_API_KEY=your_google_genai_api_key
```

Use a Gmail App Password instead of your normal Gmail password.

## How to Run

Run the script:

```bash
python main.py
```

Then enter:

1. Recipient email address
2. Email subject
3. Instructions for what the AI should write
4. `yes` to send the email after reviewing the generated draft

## Example

```text
Enter the recipient's email address: friend@example.com
Enter the email subject: Meeting Reminder

What should the AI write this email about?
-> Write a polite reminder about tomorrow's project meeting
```

The AI will generate a draft. If you approve it by typing `yes`, the email will be sent.

## Security Notes

- Do not share your `.env` file.
- Do not commit your `.env` file to GitHub.
- Use Gmail App Passwords for SMTP authentication.
- Always review the AI-generated email before sending.

## Project Structure

```text
.
├── main.py
├── README.md
└── .env
```

## Author

Created as a Python AI email automation project.



