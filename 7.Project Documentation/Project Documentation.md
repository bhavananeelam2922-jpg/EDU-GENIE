# 7. Project Documentation

## 7.1 Project Overview

EduGenie is a Google Gemini-powered Generative AI learning assistant developed to support students in their learning activities.

The application provides an interactive web interface through which students can ask educational questions, receive concept explanations, generate quizzes, summarize educational content, and create structured learning roadmaps.

The project combines a FastAPI backend, web-based frontend, and Google Gemini Generative AI capabilities to provide an interactive learning experience.

## 7.2 Problem Statement

Students often depend on multiple resources to understand concepts, practice questions, summarize study material, and plan their learning journey. Finding suitable explanations and practice material can take time.

EduGenie aims to provide a single AI-powered learning assistant where students can interact with Generative AI and obtain educational assistance based on their requirements.

## 7.3 Objectives

The main objectives of EduGenie are:

* To develop an AI-powered learning assistant.
* To provide students with quick educational assistance.
* To allow users to ask questions and receive AI-generated responses.
* To provide explanations of educational concepts.
* To generate quizzes for learning and practice.
* To summarize educational content.
* To generate structured learning roadmaps.
* To provide a simple and user-friendly interface.
* To demonstrate the practical use of Google Gemini Generative AI.

## 7.4 Technologies Used

| Technology         | Purpose                 |
| ------------------ | ----------------------- |
| Python             | Backend programming     |
| FastAPI            | Backend API development |
| Google Gemini      | Generative AI           |
| Google GenAI SDK   | Gemini integration      |
| HTML               | Frontend structure      |
| CSS                | Frontend styling        |
| Jinja2             | HTML template rendering |
| Uvicorn            | Application server      |
| Git                | Version control         |
| GitHub             | Source-code repository  |
| Visual Studio Code | Development environment |

## 7.5 System Architecture

The major components of EduGenie communicate through the following architecture:

```text
                ┌─────────────────────┐
                │       Student       │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   EduGenie Frontend │
                │      HTML + CSS     │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │    FastAPI Backend  │
                │       Python        │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Google GenAI SDK  │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │    Google Gemini    │
                │   Generative Model  │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Generated Result  │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Student Interface │
                └─────────────────────┘
```

## 7.6 Main Features

### 1. Question and Answer

Students can enter educational questions and receive AI-generated responses. This feature provides conversational assistance for understanding learning topics.

### 2. Concept Explanation

Students can enter an educational concept and receive an AI-generated explanation designed to make the topic easier to understand.

### 3. Quiz Generation

The application can generate quiz questions based on a requested educational topic, helping students practice and evaluate their understanding.

### 4. Content Summarization

EduGenie can summarize provided educational content and present the important information in a shorter and easier-to-review format.

### 5. Roadmap Generation

EduGenie can generate a structured learning roadmap for a selected topic. The roadmap organizes the learning journey progressively and helps students understand which concepts to learn and in what order.

## 7.7 How the System Works

The general working process of EduGenie is:

1. The student opens the EduGenie application.
2. The student selects a required learning feature.
3. The student enters a question, topic, or educational content.
4. The frontend sends the request to the FastAPI backend.
5. The backend processes the request.
6. The request is sent to Google Gemini through the Google GenAI SDK.
7. Gemini generates the requested response.
8. The backend receives the generated response.
9. The generated result is returned to the frontend.
10. The student views the result through the EduGenie interface.

## 7.8 Project Structure

The major project files and folders are organized as follows:

```text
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
│   └── frontend resources
│
└── README.md
```

### File Description

**main.py**

Contains the FastAPI application, backend logic, API endpoints, and Gemini integration.

**templates/index.html**

Contains the main web interface of EduGenie.

**static/**

Contains frontend styling and static resources.

**requirements.txt**

Contains the Python packages required to run the project.

**test_gemini.py**

Used for testing the Gemini integration.

**README.md**

Contains project information, setup instructions, usage information, and repository details.

## 7.9 Installation and Setup

To run EduGenie locally, the following general steps can be followed:

1. Clone or download the EduGenie repository.
2. Open the project directory in Visual Studio Code or another development environment.
3. Create and activate a Python virtual environment.
4. Install the required dependencies.
5. Configure the required Gemini API credentials.
6. Start the FastAPI application using Uvicorn.
7. Open the application in a web browser.
8. Test the available learning features.

## 7.10 Testing Summary

The completed EduGenie application was tested during development.

Testing included:

* Application startup testing
* Frontend testing
* Backend endpoint testing
* Question and Answer testing
* Concept Explanation testing
* Quiz Generation testing
* Roadmap Generation testing
* Content Summarization testing
* Gemini integration testing
* Final working model verification

The implemented features were verified using the completed application and supporting screenshots.

## 7.11 Project Results

The completed project successfully demonstrates the use of Generative AI in an educational application.

EduGenie provides students with an interactive interface for obtaining AI-generated educational assistance.

The project demonstrates the practical integration of:

* Generative AI
* Google Gemini
* Python
* FastAPI
* Web technologies
* API-based application development

## 7.12 Advantages

* Simple and user-friendly interface.
* Provides AI-powered educational assistance.
* Supports multiple learning activities.
* Provides question answering and concept explanations.
* Supports quiz generation and content summarization.
* Provides structured learning roadmaps.
* Demonstrates practical use of Generative AI.
* Can be extended with additional educational features.
* Uses a lightweight web application architecture.

## 7.13 Future Enhancements

The following features can be considered for future versions:

* User login and personalized learning profiles.
* Learning progress tracking.
* Subject-wise learning dashboards.
* More advanced quiz customization.
* Difficulty-level selection for quizzes.
* Interactive study plans.
* Support for additional educational file formats.
* Voice-based interaction.
* Improved response personalization.
* Deployment as a cloud-based application.

## 7.14 Project Repository

The complete EduGenie source code and project files are maintained in the project's GitHub repository.

Repository:

https://github.com/bhavananeelam2922-jpg/EDU-GENIE

The repository contains the application source code, project configuration, documentation, and README.

## 7.15 Project Evidence

The following project evidence was prepared as part of the submission:

* Working application screenshots
* Feature screenshots
* Testing evidence
* Project demonstration video
* GitHub repository
* Project README
* Eight-phase project documentation

These materials demonstrate the implementation, testing, and working status of the EduGenie application.

## 7.16 Conclusion

EduGenie demonstrates how Generative AI can be integrated into an educational application to assist students with learning activities.

The project successfully combines Google Gemini with a FastAPI backend and a web-based frontend to create an interactive learning assistant.

The completed working model, testing results, documentation, GitHub repository, screenshots, and demonstration video provide evidence of the project implementation and completion.
