# CodeAlpha FAQ Chatbot

## Project Overview

The AI FAQ Chatbot is a web-based application that
automatically answers user questions using Natural
Language Processing and machine learning techniques.

The system uses TF-IDF vectorization and cosine
similarity to identify the most relevant FAQ answer.

## Technologies Used

Frontend:
- HTML
- CSS
- JavaScript

Backend:
- Python
- Flask

Database:
- SQLite

AI and NLP:
- Scikit-learn
- TF-IDF
- Cosine Similarity

## Main Features

1. Interactive chatbot interface
2. Natural language question matching
3. Dynamic FAQ database
4. Admin authentication
5. Add FAQ
6. Update FAQ
7. Delete FAQ
8. Chat history
9. Dashboard statistics
10. Responsive design

## Installation

Clone the repository.

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Open the browser:

http://127.0.0.1:5000

## Admin Login

Username: admin

Password: Admin@1234

Change the default credentials before public deployment.

## Database

SQLite stores:

- FAQ questions and answers
- Admin account details
- Chat history

## AI Method

TF-IDF converts FAQ questions into numerical
vectors.

Cosine similarity compares the user's question
with stored FAQ questions.

The most relevant answer is returned when the
similarity score meets the configured threshold.