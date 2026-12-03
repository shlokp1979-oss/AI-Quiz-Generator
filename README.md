# AI Quiz Generator

A simple full stack project.

- Frontend: React JS (Create React App)
- Backend: Django + Django REST Framework
- Database: MySQL
- AI: Gemini API

This project generates multiple choice quizzes from a topic, checks answers, and saves quiz history.

## Project folders

```
AI-Quiz-Generator/
  Frontend/
  Backend/
  README.md
```

## What you need first

1. Node.js
2. Python 3
3. MySQL
4. A Gemini API key from Google AI Studio: https://aistudio.google.com/apikey

## Step 1: Create the MySQL database

Open MySQL and run:

```sql
CREATE DATABASE ai_quiz_generator CHARACTER SET utf8mb4;
```

## Step 2: Add your keys in the backend

Open this file:

```
Backend/.env
```

Change these values:

```
GEMINI_API_KEY=paste_your_real_gemini_key_here
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ai_quiz_generator
DB_HOST=127.0.0.1
DB_PORT=3306
```

Do not put the Gemini API key in the React code.

## Step 3: Run the Django backend

Open a terminal and run these commands one by one:

```
cd Backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

The backend will start at:

```
http://127.0.0.1:8000
```

API URLs:

- Generate Quiz: `http://127.0.0.1:8000/api/generate-quiz/`
- Submit Quiz: `http://127.0.0.1:8000/api/submit-quiz/`
- Quiz History: `http://127.0.0.1:8000/api/quiz-history/`

Keep this terminal open.

## Step 4: Run the React frontend

Open a second terminal and run:

```
cd Frontend
npm install
npm start
```

The website will open at:

```
http://localhost:3000
```

## How to use the website

1. Enter a topic, for example Python, HTML, or JavaScript.
2. Choose Easy, Medium, or Hard.
3. Choose 5, 10, or 15 questions.
4. Click Generate Quiz.
5. Select one answer for each question.
6. Click Next Question to go forward.
7. Click Submit Quiz when you are done.
8. See your score, then click Restart Quiz.
9. Open Quiz History to see previous results.

## If something does not work

- Make sure MySQL is running.
- Make sure the database name, username, and password in `Backend/.env` are correct.
- Make sure the Gemini API key is correct.
- Make sure the backend is running before you generate a quiz.
- Make sure both terminals stay open: one for Django and one for React.
