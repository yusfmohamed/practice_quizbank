# Simple Architecture

1. Browser: HTML templates, CSS styling and JavaScript interactions.
2. Flask application: handles login, roles, question workflow, quiz generation, submissions and results.
3. SQLite database: stores demo users, questions, quiz attempts and selected answers.

Only questions with `published` status are eligible for student quizzes. The quiz logic samples unique question records and calculates the percentage score.
