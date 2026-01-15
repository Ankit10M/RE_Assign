# Gmail to Google Sheets Automation (Python)

## 👤 Author
Ankit Mishra

---

## 📖 Project Overview
This project is a Python automation system that reads **unread emails from a Gmail inbox** and logs important email details into **Google Sheets** using official Google APIs.

The system is designed to be safe, idempotent, and reliable:
- Processes **only unread emails**
- Prevents **duplicate entries**
- Marks emails as **read after processing**
- Uses **OAuth 2.0 authentication** (no service accounts)

---

## 🎯 Objective
Each qualifying email is appended as a new row in a Google Sheet with the following columns:

| Column | Description |
|------|------------|
| From | Sender email address |
| Subject | Email subject |
| Date | Date & time received |
| Content | Email body (plain text) |

---

## 🏗️ High-Level Architecture

- Gmail Inbox(Unread Emails)
- Gmail API(OAuth 2.0)
- Python Application(Parse & Filter Emails)
- Google Sheets API(Append Rows)

---

## 📂 Project Structure

RE_Assign/
│
├── src/
│ ├── gmail_service.py   **Gmail OAuth & API service**
│ ├── sheet_service.py  **Google Sheets API logic**
│ ├── email_parser.py   **Email parsing & safety logic**
│ └── main.py   **Application entry point**
│
├── credentials/
│ └── credentials.json   **OAuth credentials (NOT COMMITTED)**
│
├── proof/   **Screenshots for proof of execution**
├── .gitignore
├── requirements.txt
├── README.md
└── config.py

---

## ⚙️ Setup Instructions

*** 1️⃣ Clone the Repository
```bash
git clone https://github.com/Ankit10M/RE_Assign.git
cd RE_Assign

*** 2️⃣ Install Dependencies 
pip install -r requirements.txt

*** 3️⃣ Google Auth Configuration
- Create Gooogle Cloud Project
- Enable:
    1. Gmail API
    2. Google Sheets API
- Configure OAuth Consent Screen(User Type External)
- Create OAuth Client Id(Desktop Application)
- Download **Credentials.json** and placed it in the credentials/ folder 
 
---

###▶️ To Run the Project

python -m src.main

---

###🔁 Duplicate Prevention Logic

- The script fetches only unread emails from the inbox
- After successful insertion into Google Sheets, each email is marked as read
- On re-running the script, previously processed emails are skipped automatically
- This ensures no duplicate rows are ever added.

---

###💾 State Persistence Method

- Gmail’s UNREAD label is used as the state mechanism
- No external database is required
- This approach is simple, reliable, and idempotent

---

###🚧 Challenges Faced & Solutions

***1️⃣ Gmail Email Structure Variations
- Some emails lacked plain-text content or had nested MIME structures
- ✅ Solved using defensive parsing and safe defaults

***2️⃣ Google Sheets Cell Size Limit
- Sheets limits each cell to 50,000 characters
- ✅ Long email bodies are safely truncated before insertion

***3️⃣ OAuth & Network Instability
- Temporary DNS or network issues during token refresh
- ✅ OAuth token handling made robust; core logic unaffected

---

###⚠️ Limitations

- HTML-only emails are partially handled
- Attachments are not processed
- OAuth requires an active internet connection

--- 

###📸 Proof of Execution

- All required screenshots are included in the /proof folder:
- Gmail inbox with unread emails
- Terminal output showing script execution
- Google Sheet populated with email data
- OAuth consent screen

--- 

###✅ Conclusion

- This project demonstrates a real-world Python automation using Google APIs with secure authentication, proper state management, and robust error handling. It fulfills all assignment requirements and is designed for reliability in production-like environments.

---

### 🎥 Demo Video

- Demo Video Link : https://drive.google.com/file/d/1X8Pz96eyUskkOPs0clu6JWghe1ml3hNT/view?usp=drivesdk
