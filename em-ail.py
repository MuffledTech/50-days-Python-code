import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# --- 1. Your email credentials ---
sender_email = "your_email@gmail.com"
app_password = "your_app_password"  # Not your normal password! Use an app password.

# --- 2. Receiver email ---
receiver_email = "receiver_email@example.com"

# --- 3. Create the email content ---
subject = "Hello from Python!"
body = """\
Hi there,

This is an automated email sent from my Python program.
Cool, right? 😎

Cheers,
Your Python Script
"""

# Create a MIME message
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

# --- 4. Send the email ---
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, app_password)
        server.send_message(message)
    print("✅ Email sent successfully!")
except Exception as e:
    print("❌ Error:", e)
