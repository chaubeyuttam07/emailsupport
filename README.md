# 📧 Email Assistant (LangChain + Gmail API)

This project is an **Email Assistant** built with **LangChain** and the **Gmail API**.  
It can read, analyze, and process your Gmail inbox using AI.  

---

## 🚀 Features
- Gmail authentication with OAuth 2.0  
- Read and modify emails using Gmail API  
- Token-based authentication (no need to log in every time)  
- Extensible backend with LangChain  

---

## 🛠️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/email-assistant.git
cd email-assistant
```

---

### 2. Create Virtual Environment
```bash
python -m venv venv
```

Activate the environment:

- **Windows (PowerShell)**
  ```bash
  .\venv\Scripts\activate
  ```

- **Mac/Linux**
  ```bash
  source venv/bin/activate
  ```

---

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 4. Configure Google Cloud (OAuth Setup)

#### Step 1: Enable Gmail API
- Go to [Google Cloud Console](https://console.cloud.google.com/)
- Create a **new project**
- Enable the **Gmail API**

#### Step 2: Configure OAuth Consent Screen
- Navigate: `APIs & Services → OAuth consent screen`
- Choose **External**
- Fill in **App name, User support email, Developer email**
- Save & Continue  

#### Step 3: Add Scopes
- On the **Scopes** screen → Click **Add or Remove Scopes**  
- Add the following:
  - `https://www.googleapis.com/auth/gmail.readonly`
  - `https://www.googleapis.com/auth/gmail.modify`
  - (Optional) `https://www.googleapis.com/auth/userinfo.email`  
- Save → Continue  

#### Step 4: Add Test Users
- Navigate to [Test Users](https://console.cloud.google.com/apis/credentials/consent?project=<YOUR_PROJECT_ID>#testusers)  
- Click **Add Users**  
- Enter your Gmail account (the same one you’ll use for login)  
- Save  

#### Step 5: Create OAuth Credentials
- Go to: `APIs & Services → Credentials → Create Credentials → OAuth Client ID`
- Application type: **Desktop App**
- Download the file → `credentials.json`
- Save it inside:  
  ```
  ./secrets/credentials.json
  ```

---

### 5. First-Time Gmail Authentication
Run:
```bash
python scripts/gmail_auth.py
```

👉 This will open a browser:
- Log in with your **test Gmail account**
- Approve the requested permissions
- A `token.json` will be generated inside `./secrets/`

---

### 6. Run the Backend
```bash
python backend/email_reader.py
```

---

## 📂 Project Structure
```
email_ai_assistant/
│── main.py
│── requirements.txt
│── README.md
│
├── data/
│   └── knowledge_base.txt
│
├── db/
│   └── (auto-created) emails.db
│
├── secrets/
│   └── credentials.json   (download from Google API Console)
│   └── token.json         (auto-created after auth)
│
├── scripts/
│   ├── init_db.py
│   └── gmail_auth.py
│
└── src/
    ├── gmail_tools.py
    ├── email_processor.py
    ├── response_generator.py
    ├── database.py
    └── dashboard.py

```

---

## ✅ Notes
- Use the **same Gmail account** that you added as a **Test User**  
- If you get **403: access_denied**, check:
  - You added your Gmail under **Test Users**
  - Your scopes are correctly configured  
