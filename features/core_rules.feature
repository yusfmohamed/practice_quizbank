Feature: Core practice quiz rules

  Scenario: Select 10 published questions only
    Given a bank with 10 published questions and 2 draft questions
    When I generate a quiz of 10 questions
    Then the quiz contains 10 questions
    And every selected question is published

  Scenario: Generated quiz contains no duplicates
    Given a bank with 15 published questions
    When I generate a quiz of 10 questions
    Then the quiz contains 10 questions
    And every selected question is unique

  Scenario: Insufficient questions do not create a full quiz
    Given a bank with 4 published questions
    When I generate a quiz of 10 questions
    Then the quiz contains 4 questions

  Scenario: Calculate a percentage score
    Given 7 correct answers out of 10
    When I calculate the score
    Then the score is 70 percent

  Scenario: Zero-question quiz has a safe score
    Given 0 correct answers out of 0
    When I calculate the score
    Then the score is 0 percent
