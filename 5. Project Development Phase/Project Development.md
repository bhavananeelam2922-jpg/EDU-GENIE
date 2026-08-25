# 5. Project Development Phase

## 5.1 Development Overview

EduGenie is a Google Gemini-powered Generative AI learning assistant developed as a web-based application. The application is designed to help students with learning activities such as asking questions, explaining concepts, generating quizzes, summarizing educational content, and creating structured learning roadmaps.

The development phase focused on implementing the planned system using a lightweight backend, a simple web interface, and Google Gemini Generative AI capabilities.

## 5.2 Development Environment

The project was developed and tested in a local development environment.

### Development Tools

* Python
* Visual Studio Code
* FastAPI
* Uvicorn
* Google GenAI SDK
* Google Gemini
* HTML
* CSS
* Jinja2
* Git
* GitHub
* Web Browser

Python was used for the backend implementation, while FastAPI was used to create the application endpoints. Uvicorn was used to run the FastAPI application locally.

## 5.3 Technologies Used

| Technology         | Purpose                                   |
| ------------------ | ----------------------------------------- |
| Python             | Backend programming and application logic |
| FastAPI            | Building backend APIs                     |
| Google Gemini      | Generative AI capabilities                |
| Google GenAI SDK   | Connecting the application with Gemini    |
| HTML               | Creating the frontend structure           |
| CSS                | Styling the user interface                |
| Jinja2             | Rendering HTML templates                  |
| Uvicorn            | Running the FastAPI application           |
| Git                | Version control                           |
| GitHub             | Source-code hosting                       |
| Visual Studio Code | Development environment                   |

## 5.4 Backend Development

The backend of EduGenie was developed using Python and FastAPI.

FastAPI manages the communication between the frontend interface and the Generative AI functionality. User requests are received through API endpoints, processed by the backend, and the generated results are returned to the frontend.

The backend provides functionality for different learning operations, including:

* Asking educational questions
* Explaining educational concepts
* Generating quizzes
* Summarizing educational content
* Generating structured learning roadmaps
* Processing user inputs and returning AI-generated responses

The backend also handles communication with the Google Gemini model through the Google GenAI SDK.

## 5.5 Frontend Development

The frontend of EduGenie was developed using HTML and CSS.

The interface was designed to provide students with a simple and user-friendly way to interact with the learning assistant.

The frontend contains controls for accessing the major learning features of the application. User input is collected through the interface and sent to the appropriate backend endpoint.

The generated response is then displayed to the user through the web interface.

## 5.6 Google Gemini Integration

Google Gemini was integrated into EduGenie to provide Generative AI capabilities.

The Google GenAI SDK for Python is used by the backend to communicate with the Gemini model. User requests are converted into appropriate prompts and sent to the model.

The generated response is received by the backend and returned to the frontend for display.

The integration enables EduGenie to provide dynamic responses instead of relying only on predefined educational content.

## 5.7 Major Features Implemented

### 1. Question and Answer

Students can enter an educational question and receive an AI-generated response. This feature can be used to understand concepts and obtain explanations in a conversational manner.

### 2. Concept Explanation

EduGenie can provide explanations for educational concepts in a simple and understandable format. Students can enter a concept and receive an AI-generated explanation.

### 3. Quiz Generation

EduGenie can generate quiz questions based on the user's requested topic. This helps students practice their understanding of different subjects.

### 4. Content Summarization

EduGenie can summarize provided educational content and present the important information in a shorter form.

### 5. Roadmap Generation

EduGenie can generate a structured learning roadmap for a selected topic. The roadmap organizes the learning journey progressively, helping students understand which concepts to learn and in what order.

## 5.8 Application Workflow

The overall workflow of EduGenie is:

1. The student opens the EduGenie web application.
2. The student selects the required learning feature.
3. The student enters a question, topic, or educational content.
4. The frontend sends the request to the FastAPI backend.
5. The backend processes the request.
6. The backend sends the appropriate prompt to Google Gemini.
7. Gemini generates the requested educational response.
8. The backend receives the generated response.
9. The response is returned to the frontend.
10. The student views the result through the EduGenie interface.

## 5.9 Project Structure

The main project components include:

```text id="sg3j4y"
EDU-GENIE/
│
├── main.py
├── requirements.txt
├── test_gemini.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── CSS and frontend resources
│
└── README.md
```

The `main.py` file contains the FastAPI backend and application logic.

The `templates` folder contains the HTML templates used by the frontend.

The `static` folder contains the frontend styling and related static resources.

The `requirements.txt` file contains the Python dependencies required to run the project.

## 5.10 Testing During Development

During development, the application was executed locally using the Uvicorn server.

The implemented features were manually tested through the web interface. Backend endpoints were also checked to verify that requests were being processed correctly.

Issues encountered during development were identified through application responses and server logs and were resolved to obtain a working model.

## 5.11 Final Development Outcome

The development phase resulted in a functional EduGenie Generative AI learning assistant.

The completed application provides students with AI-powered educational assistance through a web interface. The system successfully combines a FastAPI backend, web frontend, and Google Gemini Generative AI capabilities.

The five major learning features—Question and Answer, Concept Explanation, Quiz Generation, Content Summarization, and Roadmap Generation—were implemented as part of the working model.

## 5.12 Development Evidence

The following evidence was collected during the development of EduGenie:

* Working application screenshots
* Feature demonstration screenshots
* Backend/application execution evidence
* Final project demonstration video
* GitHub repository containing the project source code
* Project README containing setup and usage information
