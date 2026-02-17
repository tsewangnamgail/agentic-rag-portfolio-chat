# 🚀 Agentic RAG Portfolio Chat Application

An intelligent AI-powered portfolio chatbot built using **LangChain Agent architecture** and **Retrieval-Augmented Generation (RAG)**.

This application allows users to interactively explore portfolio details such as projects, skills, experience, and background through natural language conversations.

---

## 🧠 Overview

This project implements a **tool-calling AI agent** that intelligently decides whether to:

- Retrieve portfolio information using a RAG tool  
- Or respond directly using model knowledge  

The system is designed with a modular architecture and professional persona control, making it suitable for portfolio presentation and AI system demonstrations.

---

## ⚙️ Tech Stack

- **Python**
- **LangChain (Tool-Calling Agent)**
- **Groq LLM**
- **Streamlit**
- **Custom Lightweight RAG Implementation**
- **NumPy**

---

## 🏗️ Architecture

```
User
   ↓
Streamlit Frontend (Chat UI)
   ↓
Orchestrator
   ↓
LangChain Tool-Calling Agent
   ↓
Decision Layer
   ├── portfolio_rag Tool (RAG Retrieval)
   │        ↓
   │   Retrieve Relevant Portfolio Context
   │        ↓
   │   LLM Generates Grounded Response
   │
   └── Direct LLM Response (General Knowledge)
```

---

## 🔎 How It Works

1. The user asks a question in the chat interface.
2. The LangChain agent analyzes the query.
3. If the query is about portfolio-related information:
   - The agent calls the **portfolio_rag tool**.
   - Relevant context is retrieved from `profile.txt`.
   - The LLM generates a grounded response.
4. If the query is general knowledge:
   - The agent responds directly using model knowledge.
5. The final answer is presented in a professional and confident tone.

---

## ✨ Key Features

- **Agentic AI Architecture**
- **RAG as a Tool**
- **Tool-Calling Decision Logic**
- **Professional Persona Control**
- **Modular Project Structure**
- **Interactive Chat UI**
- **Lightweight & Efficient Implementation**
- **Clean Prompt Engineering**

---

## 📁 Project Structure

```
rag-agent-chat/
│
├── app/                         # Streamlit frontend
│   └── main.py
│
├── core/                        # AI system
│   ├── orchestrator.py
│   ├── agent/
│   │   ├── agent_executor.py
│   │   └── tools.py
│   │
│   ├── rag/
│   │   ├── retriever.py
│   │   ├── vectorstore.py
│   │   └── embeddings.py
│   │
│   └── memory/
│       └── chat_memory.py
│
├── data/
│   └── documents/
│       └── profile.txt
│
├── config/
│   └── settings.py
│
├── .env
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 🚀 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/agentic-rag-portfolio-chat.git
cd agentic-rag-portfolio-chat
```

### 2️⃣ Install Dependencies

```bash
uv sync
```

### 3️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_api_key_here
```

### 4️⃣ Run the Application

```bash
streamlit run app/main.py
```

---

## 🧪 Example Queries

- Who is Tsewang Namgail?
- Explain his skin cancer classification project.
- Is he suitable for an AI developer role?
- What is global warming?
- What technologies does he use?

---

## 🎯 Why This Project?

This project demonstrates:

- Understanding of **Agentic AI Systems**
- Implementation of **Retrieval-Augmented Generation (RAG)**
- Clean modular architecture
- Tool-calling AI workflows
- Production-style system design
- Professional prompt engineering
- Practical AI system integration

---

## 📌 Future Improvements

- Streaming LLM responses
- Persistent conversational memory
- Multi-tool agent expansion (Web Search + RAG)
- FastAPI backend deployment
- Dockerization for production
- Cloud deployment (AWS / GCP)

---

## 📄 License

This project is for educational and portfolio purposes.

---

## 👨‍💻 Author

**Tsewang Namgail**  
Computer Science Graduate | AI & ML Enthusiast  
