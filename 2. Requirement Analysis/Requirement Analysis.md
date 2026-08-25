# Phase 2 — Requirement Analysis

## Project Title

**EduGenie – Google Gemini Powered Learning Assistant**

## 1. Introduction

Requirement analysis defines the functional and technical requirements needed to develop EduGenie successfully.

EduGenie is a web-based AI educational assistant designed to provide students with learning support using Google's Gemini generative AI technology.

## 2. Functional Requirements

The system shall provide the following functions:

### 2.1 Ask Feature

- Accept an educational question from the user.
- Send the question to the Gemini AI model.
- Generate an AI-based educational response.
- Display the response to the user.

### 2.2 Explain Feature

- Accept a concept or topic from the user.
- Generate a simple and structured explanation.
- Provide definition, key points, working, example, applications, and summary.
- Display the generated explanation.

### 2.3 Quiz Feature

- Accept a topic from the user.
- Generate five educational questions.
- Support different question types such as multiple choice, true/false, and short-answer questions.
- Provide an answer key.

### 2.4 Summarize Feature

- Accept educational text from the user.
- Generate a concise summary.
- Identify the main idea.
- Provide important key points.
- Identify and explain important terms.
- Provide a quick revision section.

### 2.5 Roadmap Feature

- Accept a learning topic from the user.
- Generate a structured learning roadmap.
- Divide learning into Beginner, Intermediate, and Advanced levels.
- Provide important concepts and practical activities.
- Suggest project ideas and learning tips.

## 3. Non-Functional Requirements

### 3.1 Usability

The interface should be simple, clear, and easy for students to use.

### 3.2 Performance

The application should provide AI-generated responses within a reasonable amount of time, depending on the availability and response time of the AI service.

### 3.3 Reliability

The system should handle AI service errors gracefully and provide an understandable message to the user.

### 3.4 Maintainability

The application should use a modular structure so that additional educational features can be added in the future.

### 3.5 Security

Sensitive configuration information such as the Gemini API key must not be exposed in the source code or uploaded to GitHub.

The API key is stored using an environment variable.

### 3.6 Compatibility

The application should work through a modern web browser and support common desktop environments.

## 4. Hardware Requirements

The basic hardware requirements are:

- Computer or laptop
- Minimum 4 GB RAM
- Internet connection
- Keyboard and mouse
- Modern web browser

## 5. Software Requirements

The project uses the following software and technologies:

- Python
- FastAPI
- Google Gemini API
- Google GenAI Python SDK
- HTML
- CSS
- Jinja2 Templates
- Uvicorn
- python-dotenv
- Pydantic
- Git
- GitHub
- Visual Studio Code

## 6. Internet Requirements

An active internet connection is required because EduGenie communicates with the Gemini AI service to generate responses.

## 7. User Requirements

The user should be able to:

1. Open the EduGenie web application.
2. Enter a question or educational topic.
3. Select the required feature.
4. Wait for the AI-generated response.
5. Read and use the generated educational content.

## 8. System Requirements

The system requires:

- Python environment
- Required Python packages
- Valid Gemini API configuration
- FastAPI application
- Web browser
- Internet connectivity

## 9. Constraints

The project has the following constraints:

- AI responses depend on the availability of the Gemini service.
- Internet connectivity is required for AI-based features.
- AI-generated content should be reviewed by students for academic accuracy.
- API usage may be subject to service limits and availability.

## 10. Requirement Analysis Outcome

The requirement analysis identifies the functional, non-functional, hardware, software, and user requirements needed to implement EduGenie.

These requirements provide the foundation for the design, development, testing, and demonstration phases of the project.

---

**Phase 2 Status: Completed**