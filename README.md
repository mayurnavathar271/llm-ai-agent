
# LLM-Based AI Agent using Python

## Project Overview

This project implements a conversational AI chatbot using
Ollama Llama 2, LangChain, LangSmith, and Streamlit.

The application allows users to ask questions and receive
AI-generated responses through an interactive web interface.

## Technologies Used

- Python
- Ollama
- Llama 2
- LangChain
- LangSmith
- Streamlit

## Features

- Interactive chatbot interface
- Local LLM execution using Ollama
- Natural language question answering
- Conversation history
- LangSmith tracing and monitoring
- Clear chat history functionality

## Project Structure

```text
llm_ai_agent/
|
|-- streamlit_app.py
|-- app.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
|-- README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd llm-ai-agent
```

### 2. Install Ollama

Download Ollama from:

https://ollama.com/download

### 3. Download Llama 2

```bash
ollama pull llama2
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example`
as a template.

Add your own LangSmith API key.

### 6. Run the application

```bash
streamlit run streamlit_app.py
```

Open:

http://localhost:8501

## LangSmith Monitoring

LangSmith is used to trace and monitor LLM
executions and application runs.

https://smith.langchain.com/

## Author

Your Name

## License

This project is available for educational purposes.
