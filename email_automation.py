"""
EMAIL AUTOMATION SYSTEM WITH GUI (Tkinter)

Features:
1. Send bulk emails with attachments
2. Schedule emails
3. Maintain email logs
4. Simple GUI interface

Requirements:
- Python 3.8+
- pip install schedule

NOTE:
- Use Gmail App Password
- Configure credentials through environment variables
"""

import smtplib
import ssl
import os
import time
import threading
import schedule
import logging
from email.message import EmailMessage
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


# ============================
# CONFIGURATION
# ============================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

# Load credentials from environment variables
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS", "").strip()
EMAIL_PASSWORD = os.getenv("EMAIL_APP_PASSWORD", "")

LOG_FILE = "email_logs.log"


# ============================
# LOGGING SETUP
# ============================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ============================
# EMAIL FUNCTION
# ============================

def send_email(subject, body, recipients, attachments=None):

    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        messagebox.showerror(
            "Configuration Error",
            "Email credentials are not configured.\n"
            "Set EMAIL_ADDRESS and EMAIL_APP_PASSWORD first."
        )
        return

    try:
        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            SMTP_SERVER,
            SMTP_PORT,
            context=context
        ) as server:

            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

            for recipient in recipients:

                recipient = recipient.strip()

                if not recipient:
                    continue

                msg = EmailMessage()

                msg["From"] = EMAIL_ADDRESS
                msg["To"] = recipient
                msg["Subject"] = subject

                msg.set_content(body)

                # Add attachments
                if attachments:
                    for file_path in attachments:

                        if os.path.exists(file_path):

                            with open(file_path, "rb") as f:
                                data = f.read()
                                name = os.path.basename(file_path)

                            msg.add_attachment(
                                data,
                                maintype="application",
                                subtype="octet-stream",
                                filename=name
                            )

                server.send_message(msg)

                logging.info(f"Email sent to {recipient}")

        messagebox.showinfo(
            "Success",
            "Emails sent successfully!"
        )

    except Exception as e:

        logging.error(f"Email failed: {e}")

        messagebox.showerror(
            "Error",
            str(e)
        )


# ============================
# GUI ACTIONS
# ============================

def send_now():

    recipients = recipients_entry.get().split(',')

    subject = subject_entry.get()

    body = body_text.get("1.0", tk.END)

    send_email(
        subject,
        body,
        recipients,
        attachments_list
    )


def add_attachment():

    files = filedialog.askopenfilenames()

    for file in files:

        attachments_list.append(file)

        attachment_box.insert(
            tk.END,
            os.path.basename(file)
        )


def schedule_email():

    time_str = schedule_entry.get().strip()

    try:
        schedule.every().day.at(time_str).do(send_now)

        messagebox.showinfo(
            "Scheduled",
            f"Email scheduled daily at {time_str}"
        )

    except Exception:

        messagebox.showerror(
            "Invalid Time",
            "Please enter time in HH:MM format (24-hour)."
        )


def scheduler_thread():

    while True:

        schedule.run_pending()

        time.sleep(1)


# ============================
# GUI SETUP
# ============================

root = tk.Tk()

root.title("Email Automation System")

root.geometry("600x600")

attachments_list = []


# ============================
# RECIPIENTS
# ============================

tk.Label(
    root,
    text="Recipients (comma separated)"
).pack()

recipients_entry = tk.Entry(
    root,
    width=80
)

recipients_entry.pack()


# ============================
# SUBJECT
# ============================

tk.Label(
    root,
    text="Subject"
).pack()

subject_entry = tk.Entry(
    root,
    width=80
)

subject_entry.pack()


# ============================
# EMAIL BODY
# ============================

tk.Label(
    root,
    text="Email Body"
).pack()

body_text = scrolledtext.ScrolledText(
    root,
    width=70,
    height=10
)

body_text.pack()


# ============================
# ATTACHMENTS
# ============================

tk.Button(
    root,
    text="Add Attachment",
    command=add_attachment
).pack(pady=5)

attachment_box = tk.Listbox(
    root,
    width=80,
    height=4
)

attachment_box.pack()


# ============================
# SCHEDULE
# ============================

tk.Label(
    root,
    text="Schedule Time (HH:MM)"
).pack()

schedule_entry = tk.Entry(root)

schedule_entry.pack()


# ============================
# BUTTONS
# ============================

tk.Button(
    root,
    text="Send Now",
    command=send_now,
    bg="green",
    fg="white"
).pack(pady=5)

tk.Button(
    root,
    text="Schedule Email",
    command=schedule_email,
    bg="blue",
    fg="white"
).pack(pady=5)


# ============================
# START SCHEDULER
# ============================

threading.Thread(
    target=scheduler_thread,
    daemon=True
).start()


# ============================
# RUN APPLICATION
# ============================

root.mainloop()
