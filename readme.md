# AI-Powered Email Automation Agent
*An intelligent email assistant that automatically classifies customer support emails, generates AI-powered responses, and saves them as Gmail drafts using LangGraph.*


![Python](https://img.shields.io/badge/Python-3.11+-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent-green)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4.1--mini-black)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

---

# 📖 Table of Contents

- [About the Project](#-about-the-project)
- [Architecture](#-architecture)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

# 💡 About the Project

Customer support teams spend a significant amount of time reading emails, identifying the customer's issue, and drafting responses. This project automates the first stage of that workflow using Large Language Models (LLMs), Gmail API, and LangGraph.

The AI-powered Email Automation Agent monitors unread Gmail messages, determines whether an email is a customer support request, classifies it into predefined categories, generates a professional response using OpenAI's GPT model, and saves the response as a Gmail draft for human review.

Instead of automatically replying to customers, Version 1 follows a **human-in-the-loop** approach by creating drafts, allowing support teams to review AI-generated responses before sending them.

---

# 🏗 Architecture

```
                    START
                      │
                      ▼
            Read Unread Gmail Email
                      │
                      ▼
             Classify Email (LLM)
             ┌────────┴────────┐
             │                 │
             ▼                 ▼
          Others       Customer Support
             │                 │
             ▼                 ▼
            END        Generate AI Reply
                               │
                               ▼
                      Create Gmail Draft
                               │
                               ▼
                              END
```

The workflow is orchestrated using **LangGraph**, where each task is implemented as an independent node.

---

# ✨ Key Features

### 📩 Gmail Integration
Reads unread emails directly from Gmail using the Gmail API with OAuth 2.0 authentication.

### 🤖 AI Email Classification
Uses OpenAI GPT to determine whether an email is a customer support request and classifies it into one of the following categories:

- Billing
- Technical Support
- Sales
- General Inquiry
- Others

### ✍ AI Response Generation
Generates polite, professional customer support responses using GPT-4.1 Mini.

### 📄 Automatic Gmail Draft Creation
Instead of automatically sending emails, the generated response is saved as a Gmail draft for review.

### 🔀 LangGraph Workflow
The entire automation pipeline is orchestrated using LangGraph, making it easy to extend with additional nodes and workflows.

---

# 🛠 Tech Stack

- Python
- LangGraph
- OpenAI API
- Gmail API
- Google OAuth 2.0
- python-dotenv

---

# 🛠 Prerequisites

Before running the project, make sure you have:

- Python 3.10+
- OpenAI API Key
- Google Cloud Project
- Gmail API Enabled
- OAuth Desktop Credentials (`credentials.json`)

You'll also need:

```
credentials.json
```

downloaded from Google Cloud Console.

---

# 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/Abdullahalam379/email-automation-agent.git
```

### Navigate into the project

```bash
cd email-automation-agent
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```
OPENAI_API_KEY=your_openai_api_key
```

### Place your Google OAuth credentials

Download your OAuth Desktop credentials from Google Cloud and place them in the project root:

```
credentials.json
```

### Run the application

```bash
python app/main.py
```

The first run will open a browser asking you to authorize your Gmail account.Check the permission to read and draft your email account.

After authorization, a `token.json` file will be generated automatically.

---

# 💻 Usage

Running the application:

```bash
python app/main.py
```

Example workflow:

```
Unread Email
      │
      ▼
Refund Request

      │
      ▼

Category:
Billing

      │
      ▼

Generate AI Response

      │
      ▼

Create Gmail Draft

      │
      ▼

Done ✅
```

For non-customer-support emails:

```
Unread Email

↓

Category:
Others

↓

Skipped
```

---

# 📂 Project Structure

```
email_automation_agent/
│
├── app/
│   ├── gmail.py
│   ├── graph.py
│   ├── llm.py
│   ├── main.py
│   ├── nodes.py
│   └── state.py
│
├── credentials.json
├── token.json
├── .env
├── requirements.txt
└── README.md
```

---

# 🗺 Roadmap

## Version 1 ✅

- [x] Gmail API Integration
- [x] Gmail OAuth Authentication
- [x] Read Unread Emails
- [x] AI Email Classification
- [x] AI Response Generation
- [x] Gmail Draft Creation
- [x] LangGraph Workflow

## Future Improvements

- [ ] Retrieve company policies using RAG
- [ ] Human approval dashboard
- [ ] Auto-send approved responses
- [ ] Support for multiple inboxes
- [ ] Email priority detection
- [ ] Attachment handling
- [ ] Conversation history awareness
- [ ] Docker support
- [ ] Unit tests
- [ ] Deploy as a background service

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve the project:

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature/your-feature
```

3. Commit your changes.

```bash
git commit -m "Add your feature"
```

4. Push your branch.

```bash
git push origin feature/your-feature
```

5. Open a Pull Request.

---

# 📜 License

This project is licensed under the MIT License.

---

# 📫 Contact

**Abdullah**

GitHub: https://github.com/Abdullahalam379

LinkedIn: https://linkedin.com/in/alam-abdullah

Email: abdullahclass12310@gmail.com
