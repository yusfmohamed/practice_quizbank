# Practice Quiz Bank: User Stories and Acceptance Criteria

The identifiers below are aligned with the team's Jira backlog (PQB1-59 to PQB1-73). Keep Jira as the source of truth for story status, assignees, story points, and sprint placement.

## Epic 1 — Question Management

### PQB1-59 — Create MCQ Questions (5 points)
As a TA, I want to create multiple-choice questions with four answer options and one correct answer, so that students can practise their course materials.

- **Given** the TA is logged in
- **When** the TA enters a question, four options, selects exactly one correct option, and saves
- **Then** the system saves the question as a draft and shows it in My Questions
- **And** the system rejects incomplete question data

### PQB1-60 — Add Explanations to Questions (2 points)
As a TA, I want to add explanations to questions, so that students can understand the correct answer.

- **Given** the TA is creating a question
- **When** the TA enters an explanation and saves the question
- **Then** the explanation is stored with that question
- **And** an empty required explanation prevents saving

### PQB1-61 — Tag Questions by Course and Week (3 points)
As a TA, I want to tag questions by course and week, so that students can practise a selected topic.

- **Given** the TA is creating a question
- **When** the TA selects a course and enters a positive week number
- **Then** the course and week are stored with the question
- **And** an invalid week is rejected

### PQB1-62 — Save Questions as Draft (3 points)
As a TA, I want to save questions as drafts, so that I can finish them before review.

- **Given** the TA has entered a valid question
- **When** the TA saves it
- **Then** the question has Draft status and is not available to students

## Epic 2 — Question Review and Publishing

### PQB1-63 — View Questions for Review (3 points)
As an instructor, I want to view submitted questions, so that I can review them.

- **Given** one or more TAs have submitted questions
- **When** the instructor opens the review page
- **Then** all pending questions and their authors are displayed

### PQB1-64 — Approve or Reject Questions (5 points)
As an instructor, I want to approve or reject submitted questions, so that only suitable questions can be published.

- **Given** a question has Pending status
- **When** the instructor selects Approve or Reject
- **Then** the question status changes to the selected decision
- **And** a non-pending question cannot be reviewed again

### PQB1-65 — Publish Approved Questions (3 points)
As an instructor, I want to publish approved questions, so that students can use them in quizzes.

- **Given** a question has Approved status
- **When** the instructor selects Publish
- **Then** its status becomes Published
- **And** only Published questions are eligible for student quizzes

## Epic 3 — Quiz Generation and Taking

### PQB1-66 — Select Course and Week (2 points)
As a student, I want to select a course and week, so that I can practise the material I am studying.

- **Given** the student is logged in
- **When** the student selects a course and a positive week number
- **Then** the quiz request uses that exact course and week

### PQB1-67 — Generate Random 10-Question Quiz (8 points)
As a student, I want to generate a random 10-question quiz, so that each practice attempt is varied.

- **Given** at least 10 Published questions exist for the selected course and week
- **When** the student starts a quiz
- **Then** exactly 10 unique eligible questions are selected at random
- **And** fewer than 10 eligible questions prevents quiz creation and displays a clear message

### PQB1-68 — Answer Quiz Questions (5 points)
As a student, I want to answer quiz questions, so that I can test my understanding.

- **Given** the student has an active quiz
- **When** the student selects an answer for a question
- **Then** the selected answer is recorded for that quiz attempt
- **And** invalid answer values are not accepted

### PQB1-69 — Submit Quiz (3 points)
As a student, I want to submit my quiz, so that my attempt can be scored.

- **Given** the student has an active quiz
- **When** the student submits all required answers
- **Then** the attempt is marked completed and cannot be edited again

## Epic 4 — Results and Quiz History

### PQB1-70 — Calculate and View Quiz Score (3 points)
As a student, I want to calculate and view my quiz score, so that I can measure my performance.

- **Given** the student has submitted a 10-question quiz with 7 correct answers
- **When** the system calculates the result
- **Then** the displayed score is 70 percent

### PQB1-71 — Review Answer Explanations (3 points)
As a student, I want to review answer explanations, so that I can learn from my mistakes.

- **Given** the student has completed a quiz
- **When** the student opens the result review
- **Then** each question displays the student's answer, the correct answer, and its explanation

### PQB1-72 — View Quiz History by Topic (5 points)
As a student, I want to view quiz history by topic, so that I can track my progress.

- **Given** the student has completed quiz attempts
- **When** the student opens quiz history for a course and week
- **Then** only matching attempts are displayed with their scores

### PQB1-73 — View Previous Quiz Attempt Details (5 points)
As a student, I want to view previous quiz attempt details, so that I can review my past performance.

- **Given** the student has completed a quiz attempt
- **When** the student opens that attempt from history
- **Then** its questions, submitted answers, correct answers, explanations, and score are displayed
