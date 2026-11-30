# AI Text Summarizer

![App screenshot](image.png)

A Flask web app that summarizes pasted text using the Google Gemini API.
Choose a short, medium, or long summary.

Live link: https://practice-009-summarizer.onrender.com/

Note: the first load may take up to a minute (free hosting wakes up).

## Features

- Summary length: 1, 3, or 6 sentences
- Input limit of 1000 characters
- Character counter, Clear button, and Copy button
- Rate limit of 10 requests per minute per visitor
- API key stored in an environment variable, never in the code

## Tools

Python, Flask, Flask-Limiter, Google Gemini API, HTML, CSS, JavaScript

## Run it on your PC

1. Clone the repo https://github.com/elcollados/practice-009-Summarizer.git
2. Install packages: `pip install -r requirements.txt`
3. Create a `.env` file with: `GEMINI_API_KEY=your_key_here`
4. Run: `python app.py`
5. Open http://127.0.0.1:5000

## About this project

I am a self-taught beginner learning to become a developer.
Most of the code in this project was written with AI help (Claude).
I retyped it myself, and I am learning how each part works.
Next, I will build projects with more of my own code.