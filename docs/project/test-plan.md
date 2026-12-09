# Test Plan

## Unit tests
- Score percentage calculation.
- Rounding to the nearest whole percentage.
- Zero-question edge case.
- Published-only question selection.
- No repeated question IDs in a generated quiz.

## Manual role workflow
- TA creates, saves and submits a question.
- Instructor approves/rejects and publishes approved questions.
- Student starts a quiz, answers all questions, submits, sees explanations and opens history.

## Before submission
Add integration tests for Flask routes and database workflows. Ensure the CI workflow is green on the team's main branch.
