# 📧 Email Automation System

A Python-powered desktop application that makes email communication easier through automation. Send individual emails, distribute a single email to multiple recipients, attach files, and schedule emails — all through a simple graphical interface.

## ✨ Features

- 📩 **Single Email Sending** – Compose and send emails to individual recipients.
- 👥 **Bulk Email Sending** – Send one email to multiple people simultaneously.
- 📎 **File Attachments** – Attach documents, images, PDFs, and other supported files.
- ⏰ **Scheduled Emails** – Schedule emails to be sent automatically at a specified time.
- 🖥️ **User-Friendly GUI** – Simple desktop interface developed using Tkinter.
- 🔐 **Secure Authentication** – Uses Gmail App Password authentication instead of your regular Gmail password.
- 🛡️ **SSL/TLS Encryption** – Protects communication between the application and Gmail's mail server.
- 📝 **Email Logging** – Maintain records of email-sending activities.
- 🔑 **Environment Variables** – Keep sensitive credentials outside the source code.

## 🎯 Main Uses

1. 👤 **Personal Communication** – Send emails to individuals for everyday communication.
2. 👥 **Bulk Email Distribution** – Send a single email to multiple recipients at once.
3. 🎓 **Academic Communication** – Share assignments, notices, documents, and updates with classmates.
4. 💼 **Professional Communication** – Distribute reports, announcements, and business-related messages.
5. ⏳ **Automated Scheduling** – Schedule emails to be sent at a selected time.
6. 📂 **Document Sharing** – Send multiple types of files as email attachments.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Core programming language |
| 🖥️ Tkinter | Graphical user interface |
| 📧 SMTP / smtplib | Email communication |
| 🔒 SSL/TLS | Secure email-server connection |
| ✉️ EmailMessage | Email composition and attachments |
| ⏰ Schedule | Task scheduling |
| 🧵 Threading | Background task execution |
| 📋 Logging | Activity and error logging |

## 🔐 Gmail App Password Setup Guide

To use this application with Gmail, you need a **Gmail App Password**. It is different from your regular Google Account password.

Follow these steps:

### Step 1 – Open Your Google Account
Visit [Google Account](https://myaccount.google.com/) and sign in.

### Step 2 – Enable 2-Step Verification
1. Open **Security**.
2. Find **How you sign in to Google**.
3. Select **2-Step Verification**.
4. Follow Google's instructions to enable it.

### Step 3 – Open App Passwords
Visit Google's [App Passwords page](https://myaccount.google.com/apppasswords).

You may be asked to sign in again.

### Step 4 – Generate an App Password
1. Enter an app name, for example: `Email Automation System`.
2. Click **Create**.
3. Google will generate a 16-character App Password.

<text color="secondary" size="sm">Note: App Passwords may not be available for some accounts, including certain work, school, or Advanced Protection accounts.</text>

### Step 5 – Configure Your Credentials

Set your Gmail address and generated App Password through environment variables in PowerShell:

```powershell
$env:EMAIL_ADDRESS="your_email@gmail.com"
$env:EMAIL_APP_PASSWORD="your_16_character_app_password"
```

**⚠️ Security Reminder:** Never share your App Password or upload it to GitHub. If it becomes exposed, revoke it and generate a new one.

## 🔒 Security & Privacy

Security is an important consideration in this project.

- 🔑 Uses Gmail App Password authentication.
- 🔐 Keeps credentials outside the source code through environment variables.
- 🛡️ Uses SMTP over SSL/TLS to encrypt communication between the application and Gmail's mail server.
- 📝 Avoids intentionally storing email passwords in activity logs.

**Encryption clarification:** This project uses SSL/TLS encryption in transit. It does not currently implement true End-to-End Encryption (E2EE). Email providers and recipient mail servers may still process or access email content according to their systems and policies.

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Email-Automation-System.git
```

### 2. Open the Project Folder

```bash
cd Email-Automation-System
```

### 3. Install Dependencies

```bash
pip install schedule
```

Tkinter and the other modules used are included with standard Python installations in most Windows setups.

### 4. Configure Gmail Credentials

Follow the **Gmail App Password Setup Guide** above and configure your environment variables.

### 5. Run the Application

```bash
python Email.py
```

## 📁 Project Structure

```text
Email-Automation-System/
│
├── 📄 Email.py
├── 📄 README.md
├── 📄 requirements.txt
├── 📄 .gitignore
└── 📄 email_logs.log
```

*Note: The log file may be generated automatically when the application runs.*

## 🔮 Future Improvements

- 📇 Contact management and recipient groups.
- 📨 Reusable email templates.
- 📊 Delivery status and improved error reporting.
- 🔁 Recurring email scheduling.
- 🎨 More advanced and responsive user interface.
- 🧵 Safer background scheduling and task management.
- 🌐 Support for additional email providers.

## 🎓 Learning Outcomes

This project demonstrates practical applications of Python programming:

- GUI development using Tkinter.
- SMTP-based email automation.
- Secure credential management.
- File handling and email attachments.
- Task scheduling and threading.
- Exception handling and logging.

## 👨‍💻 Author

**Muneeb**  
🎓 BS Avionics Engineering Student  
💻 Interested in Python Programming, Software Development, and Aviation Technology.

---

⭐ *If you find this project useful, consider giving the repository a star!*

*Built with Python 🐍 and a passion for automation.*
