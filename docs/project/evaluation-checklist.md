# Instructor Evaluation Readiness Checklist

Use this checklist as a live evidence tracker. A checked box means the repository or linked system has evidence; it does not replace the instructor's original rubric.

## Repository and application

- [ ] Public deployed application URL opens without local-machine setup. **Pending:** another teammate is handling Render deployment and the public URL.
- [ ] All four MVP epics work end-to-end using the deployed app. **Pending:** must be tested on the live deployment.
- [ ] The key project rule is demonstrated. **Pending:** prepare and record the actual demo.
- [x] CI is green on the latest `main` commit. **Verified:** GitHub Actions run #82 succeeded on commit `a6ba17c5950dbf6e3f3cd2e029fc323292f29c58`.
- [x] Full-project coverage is at least 80% across `app.py`, `database.py` and `quiz_logic.py`. **Verified:** the successful CI run passed the configured `--cov-fail-under=80` gate.
- [ ] At least five Gherkin scenarios execute and pass with expected behavior. **Partially verified:** five scenarios are defined and wired to pytest; CI passed, but the insufficient-questions scenario currently expects a 4-question quiz while the user story says quiz creation should be prevented. Align these before marking complete.
- [ ] Release tag `v1.0` exists and points to the evaluated commit.
- [x] README and `docs/ai-log.md` are present in the repository.
- [ ] Definition of Done is present and formally agreed by the team. **Present in repository; team agreement not verified.**
- [ ] Sprint 4 retrospective action items are completed with the team.
- [ ] Feedback from at least three real users is recorded. **Pending:** feedback template exists, but no real user entries have been supplied.

## Jira

- [x] At least 15 stories have Given-When-Then acceptance criteria in `docs/project/user-stories.md` (15 stories across four epics).
- [ ] Each sprint has a Sprint Goal. **Pending:** verify and record the goals on the actual Jira board.
- [ ] Burndown or velocity chart is available.
- [ ] Story statuses, assignees, estimates and sprint allocation match actual work.

## Team and individual evaluation

- [ ] Every member has their own commits in the repository. **Pending:** verify the contribution history for every member.
- [ ] Peer evaluation form is completed by the team.
- [ ] Each member can show one delivered story, its acceptance criteria and their commit/PR.
- [ ] Each member can explain code they wrote and its test.
- [ ] Every member can explain the team's Agile and engineering practices.
- [ ] Ten-minute demo is rehearsed and every member speaks.

## Build and deployment preparation

- [x] `Dockerfile` is present and the latest successful CI run built the Docker image and passed the container smoke test.
- [x] `.github/workflows/ci.yml` runs on pushes and pull requests and includes lint, pytest/coverage, Docker build and container smoke test.
- [x] `render.yaml` was removed from `main` as requested; Render setup and public URL are left for the teammate handling deployment.
- [ ] After deployment, verify persistent storage and test signup/login, TA question creation/submission, instructor review/publishing, student quiz generation/submission, results and history.

## Evaluation form

Complete only the first section before the team's turn: group, team number, project idea number/title, date/hall, repository link, deployed app URL, Jira board link, and each member's student ID, full name and role. Leave Present, Parts A/B/C and examiner sign-off blank for the examiner.

## Evidence links

- Repository: https://github.com/Janahazem0/Practice_Quiz_Bank
- Pull request: https://github.com/Janahazem0/Practice_Quiz_Bank/pull/1
- Latest successful CI run: https://github.com/Janahazem0/Practice_Quiz_Bank/actions/runs/48173386573
- Jira board: TO COMPLETE
- Public app URL: TO COMPLETE
- v1.0 release: TO COMPLETE

## Important note

This checklist is updated from the current repository evidence and work completed in ChatGPT. The instructor's original requirement message/PDF was not available for an exact line-by-line comparison. Verify this list against the official rubric before submission.
