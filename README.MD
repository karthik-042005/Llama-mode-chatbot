# 🦙 Llama Chatbot

A simple AI chatbot built using **Python**, **Ollama**, and **Llama 3.2**. This project demonstrates how to connect a local Large Language Model (LLM) with a custom knowledge base to answer user queries.

---

## 🚀 Features

- 🦙 Local Llama 3.2 model using Ollama
- 📚 Custom knowledge base (`knowledge.txt`)
- 💬 Interactive chatbot
- ⚡ Fast local inference
- 🔒 Runs completely offline after model download
- 🐍 Beginner-friendly Python implementation

---

## 🛠️ Tech Stack

- Python 3.x
- Ollama
- Llama 3.2
- Requests

---

## 📂 Project Structure

```text
Llama-Chatbot/
│
├── app.py
├── knowledge.txt
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Llama-Chatbot.git
```

### 2. Go to the project folder

```bash
cd Llama-Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🦙 Download the Llama Model

Install Ollama first.

Then run:

```bash
ollama run llama3.2
```

---

## ▶️ Run the Chatbot

```bash
python app.py
```

---

## 💡 Example Questions

- What is Artificial Intelligence?
- Do you provide home delivery?
- What are your business hours?
- Do you accept UPI?
- What sweets are available?

---

## 📚 Knowledge Base

The chatbot reads information from:

```text
knowledge.txt
```

You can modify this file to create chatbots for different businesses or use cases.

---

## 🔮 Future Improvements

- Streamlit ChatGPT UI
- Chat History
- Conversation Memory
- RAG (Retrieval-Augmented Generation)
- FAISS Vector Database
- PDF Chatbot
- Voice Assistant
- Web Deployment

---

## 👨‍💻 Author

**Karthik S**

AI Engineer | Machine Learning | Generative AI | Backend Developer

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.