# LearnMate AI – Intelligent AI-Powered Study Assistant

**LearnMate AI** is an AI-powered study assistant that helps students understand topics more effectively by generating structured educational content using Large Language Models (LLMs).

Built with **React, Python, Flask, LangChain, and the NVIDIA API**, the application generates topic explanations, concise summaries, and quizzes through an integrated AI backend.

This project is also a hands-on exploration of Generative AI engineering concepts, including LLM integration, prompt engineering, LCEL, chains, output parsers, structured responses, and tool calling.

## Features

| Feature | Description | Status |
|---|---|---|
| Topic Input | Enter a topic to generate study material | Implemented |
| AI Explanation | Generate an explanation of the requested topic | Implemented |
| Topic Summary | Generate a concise summary | Implemented |
| Quiz Generation | Generate quiz content for practice | Implemented |
| Markdown Rendering | Display generated content with Markdown formatting | Implemented |
| AI Tutor | Interactive question-answering | Planned |
| Study Planner | Generate personalized study schedules | Planned |
| Document-based Q&A | Ask questions about uploaded documents | Planned |
| Conversation Memory | Retain context across conversations | Planned |

## LangChain Concepts Explored

The backend development and learning workflow covers:

- LangChain fundamentals
- LLM integration and chat models
- PromptTemplate and ChatPromptTemplate
- Prompt engineering
- Chains and sequential workflows
- Runnable Interface
- LangChain Expression Language (LCEL)
- StringOutputParser
- JsonOutputParser
- PydanticOutputParser
- Custom tools and tool calling
- Structured output generation

*These concepts represent the broader learning and development scope; not every concept is necessarily part of the current frontend generation workflow.*

## Technology Stack

**Frontend**
- React.js
- Vite
- Tailwind CSS
- Lucide React
- React Markdown
- Remark GFM
- JavaScript Fetch API

**Backend**
- Python
- Flask
- Flask-CORS
- Pydantic

**AI and LLM**
- LangChain
- LangChain OpenAI integration
- NVIDIA API
- Large Language Models (LLMs)

**Development and Testing**
- Git and GitHub
- Postman
- VS Code
- Python Virtual Environment

## System Architecture

```text
             USER
               |
               v
        REACT FRONTEND
               |
          HTTP POST
               |
               v
         FLASK REST API
               |
               v
       REQUEST VALIDATION
               |
               v
       LANGCHAIN WORKFLOW
               |
          PROMPT TEMPLATE
               |
               v
           CHAT MODEL
               |
               v
          NVIDIA API
               |
               v
       GENERATED CONTENT
               |
               v
       API RESPONSE (JSON)
               |
               v
        REACT FRONTEND
               |
               v
       MARKDOWN RENDERING
               |
               v
       EXPLANATION, SUMMARY
             AND QUIZ
```

## Project Structure

```text
LearnMate-AI/
│
├── backend/
│   ├── src/
│   │   ├── agents/
│   │   ├── chains/
│   │   ├── llm/
│   │   ├── parsers/
│   │   └── prompts/
│   │
│   ├── app.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── .env.example
│
├── .gitignore
└── README.md
```

*The structure above is representative. Keep the paths aligned with the actual files in your repository.*

## API Endpoint

**Generate Study Material**

`POST /api/study-material`

Request:

```json
{
  "topic": "Machine Learning"
}
```

The API returns a JSON response containing:

- `topic`
- `explanation`
- `summary`
- `quiz`

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/Gaurav-Padmane/LearnMate-AI.git
cd LearnMate-AI
```

### 2. Set up the backend

```bash
cd backend
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and configure your NVIDIA API credentials.

Start the Flask backend using the actual application entry point:

```bash
python -m src.app
```

### 3. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file using `.env.example` and configure the backend URL:

```env
VITE_API_BASE_URL=http://127.0.0.1:5000
```

Start the frontend:

```bash
npm run dev
```

Open the local URL displayed by Vite in your browser.

## Testing

The backend API has been tested using Postman, including:

- Successful study-material generation
- Missing and empty topic validation
- Invalid JSON requests
- Unknown routes
- Unsupported HTTP methods
- Internal server error handling

Frontend and backend integration has also been tested locally.

## Project Status

**Local development and frontend-backend integration completed.**

The current application successfully generates explanations, summaries, and quizzes from user-provided topics. Deployment and further enhancements remain part of the development roadmap.

## Future Enhancements

- Retrieval-Augmented Generation (RAG)
- Document-based question answering
- Interactive AI tutoring
- Conversation memory
- User authentication
- Study history
- Personalized learning recommendations
- Cloud deployment and monitoring

## Learning Outcomes

Through this project, I am gaining practical experience in:

- Building Generative AI applications
- Integrating LLM APIs with Python
- Designing modular LangChain workflows
- Developing REST APIs using Flask
- Connecting React applications with AI backends
- Implementing structured outputs and validation
- Testing full-stack AI applications
- Managing projects using Git and GitHub

## Author

Developed as a hands-on Generative AI engineering project focused on LangChain, LLM integration, and full-stack AI application development.

---

**LearnMate AI – Learn Smarter. Understand Better. Build Continuously.**