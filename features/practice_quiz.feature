Feature: Practice Quiz Bank

  Scenario: TA creates an MCQ question
    Given the TA is logged in
    When the TA enters a question, four options, a correct answer and an explanation
    Then the question is saved as a draft

  Scenario: TA tags a question by course and week
    Given the TA is creating a question
    When the TA enters a course and week
    Then the question is stored with that course and week

  Scenario: TA submits a draft for review
    Given the TA has saved a draft question
    When the TA submits it for review
    Then its status becomes pending

  Scenario: Instructor reviews a submitted question
    Given a question is pending
    When the instructor approves it
    Then its status becomes approved

  Scenario: Instructor rejects a submitted question
    Given a question is pending
    When the instructor rejects it
    Then its status becomes rejected

  Scenario: Instructor publishes an approved question
    Given a question is approved
    When the instructor publishes it
    Then its status becomes published

  Scenario: Draft questions are not shown in student quizzes
    Given a question is still a draft
    When a student starts a quiz
    Then the draft question is not selected

  Scenario: Student selects course and week
    Given the student is logged in
    When the student selects a course and week
    Then the quiz uses questions tagged with that course and week

  Scenario: Student receives ten random questions
    Given at least ten published questions exist for the selected course and week
    When the student starts a quiz
    Then the quiz contains ten questions

  Scenario: Quiz does not repeat a question
    Given at least ten published questions exist
    When the quiz is generated
    Then every selected question is unique

  Scenario: Student answers quiz questions
    Given the student has an active quiz
    When the student selects an option for each question
    Then each answer is saved for that attempt

  Scenario: Student submits a quiz
    Given the student has answered every question
    When the student submits the quiz
    Then the attempt is marked completed

  Scenario: System calculates the quiz score
    Given the student answered seven out of ten questions correctly
    When the system calculates the score
    Then the displayed score is seventy percent

  Scenario: Student reviews explanations
    Given the student has completed a quiz
    When the student opens the result page
    Then each question explanation is displayed

  Scenario: Student views quiz history
    Given the student has completed previous quizzes
    When the student opens quiz history
    Then previous attempts and scores are displayed
