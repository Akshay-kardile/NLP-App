NLP Desktop App (Tkinter + Komprehend API)

A GUI-based Natural Language Processing desktop application built using Python and Tkinter. The app provides login/registration and allows users to perform Sentiment Analysis, Emotion Prediction, and Named Entity Recognition (NER) on text using an external NLP API.

Features
Login & Registration system
User data stored in a JSON file


Home dashboard with 3 NLP tools

Sentiment Analysis
Emotion Prediction
Named Entity Recognition
Simple and clean Tkinter GUI

Technologies Used
Python
Tkinter
Komprehend NLP API
JSON (for storing login data)


Project Structure
project/
│── main.py (GUI code)
│── mydb.py (database logic - JSON storage)
│── nlp_API.py (API integration)
│── resources/
│    └── favicon.ico
│── users.json


How to Run
Clone the repository

git clone https://github.com/Akshay-Kardile/nlp-app.git
cd nlp-app


Install requirements
pip install requests


Add your Komprehend API key inside nlp_API.py.

Run the app
python main.py

Usage

Register a new account

Login


Choose a feature:

Sentiment Analysis
Emotion Prediction
NER

Enter text and view results instantly


Purpose
This project demonstrates integration of NLP APIs with a Python GUI, including authentication and multi-page navigation. It is ideal for students learning AI, NLP, and Tkinter app development.


Future Improvements

Better UI design
Password hashing
Database (SQLite/MySQL)
Model-based NLP instead of API
Export results


Author

Akshay Kardile
AI & Data Science Student
Pune, India
