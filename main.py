import os

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai


load_dotenv()

app = FastAPI()


# =========================
# Gemini Setup
# =========================

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


# =========================
# Frontend Setup
# =========================

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# =========================
# Request Model
# =========================

class Question(BaseModel):
    question: str


# =========================
# Home Page
# =========================

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# =========================
# ASK ENDPOINT
# =========================

@app.post("/ask")
def ask_question(data: Question):

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=data.question
        )

        return {
            "question": data.question,
            "answer": response.text
        }

    except Exception as e:

        print("Ask Gemini Error:", e)

        return {
            "question": data.question,
            "answer": "⚠️ EduGenie is temporarily unable to answer because the AI service is busy. Please try again later."
        }


# =========================
# EXPLAIN ENDPOINT
# =========================

@app.post("/explain")
def explain_concept(data: Question):

    prompt = f"""
You are EduGenie, an AI educational assistant.

Explain the following concept to a BTech student in a simple,
clear and educational way.

Concept:
{data.question}

Use this structure:

1. Simple Definition
2. Key Points
3. How It Works
4. Simple Example
5. Real-World Applications
6. Quick Summary

Keep the explanation technically accurate but easy to understand.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "question": data.question,
            "answer": response.text
        }

    except Exception as e:

        print("Explain Gemini Error:", e)

        return {
            "question": data.question,
            "answer": "⚠️ EduGenie is temporarily unable to explain this concept because the AI service is busy. Please try again later."
        }


# =========================
# QUIZ ENDPOINT
# =========================

@app.post("/quiz")
def generate_quiz(data: Question):

    prompt = f"""
You are EduGenie, an AI educational assistant.

Create a quiz for a BTech student based on this topic:

{data.question}

Generate 5 questions.

Use a mixture of:
- Multiple Choice Questions
- True or False
- Short Answer Questions

For multiple choice questions, provide 4 options.

After all questions, provide an Answer Key.

Use this structure:

📝 QUIZ

Question 1:
[Question]

A. [Option]
B. [Option]
C. [Option]
D. [Option]

Question 2:
[Question]

Question 3:
[Question]

Question 4:
[Question]

Question 5:
[Question]

Answer Key:
1. [Answer]
2. [Answer]
3. [Answer]
4. [Answer]
5. [Answer]

Keep the questions educational, clear and relevant to the given topic.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "question": data.question,
            "answer": response.text
        }

    except Exception as e:

        print("Quiz Gemini Error:", e)

        return {
            "question": data.question,
            "answer": "⚠️ EduGenie is temporarily unable to generate the quiz because the AI service is busy. Please try again later."
        }


# =========================
# SUMMARIZE ENDPOINT
# =========================

@app.post("/summarize")
def summarize_text(data: Question):

    prompt = f"""
You are EduGenie, an AI educational assistant.

Summarize the following educational text clearly and accurately.

TEXT:
{data.question}

Use this structure:

📄 SUMMARY

Main Idea:
Give the main idea in 2-3 sentences.

Key Points:
• Point 1
• Point 2
• Point 3
• Point 4

Important Terms:
List important terms from the text and briefly explain them.

Quick Revision:
Give a short revision summary that a student can quickly study.

Do not add information that is not present in the original text.
Keep the summary concise and easy to understand.
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "question": data.question,
            "answer": response.text
        }

    except Exception as e:

        print("Summarize Gemini Error:", e)

        return {
            "question": data.question,
            "answer": "⚠️ EduGenie is temporarily unable to generate the summary because the AI service is busy. Please try again later."
        }


# =========================
# LEARNING ROADMAP ENDPOINT
# =========================

@app.post("/roadmap")
def generate_roadmap(data: Question):

    prompt = f"""
You are EduGenie, an AI educational assistant.

Create a structured learning roadmap for a BTech student who wants to learn:

{data.question}

Create a clear roadmap divided into three levels:

1. Beginner
2. Intermediate
3. Advanced

For each level include:
- Topics to learn
- Important concepts
- Practical activities or exercises

Also provide:
- Recommended learning order
- Suggested projects for practice
- Tips for progressing to the next level

Keep the roadmap practical, educational, clear and easy to follow.

Use this structure:

🗺️ LEARNING ROADMAP

Topic:
[Topic]

LEVEL 1 — BEGINNER

Topics:
- ...
- ...

Important Concepts:
- ...
- ...

Practice:
- ...
- ...

LEVEL 2 — INTERMEDIATE

Topics:
- ...
- ...

Important Concepts:
- ...
- ...

Practice:
- ...
- ...

LEVEL 3 — ADVANCED

Topics:
- ...
- ...

Important Concepts:
- ...
- ...

Practice:
- ...
- ...

RECOMMENDED LEARNING ORDER:

1. ...
2. ...
3. ...

PROJECT IDEAS:

1. ...
2. ...
3. ...

LEARNING TIPS:

- ...
- ...
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "question": data.question,
            "answer": response.text
        }

    except Exception as e:

        print("Roadmap Gemini Error:", e)

        return {
            "question": data.question,
            "answer": "⚠️ EduGenie is temporarily unable to generate the learning roadmap because the AI service is busy. Please try again later."
        }