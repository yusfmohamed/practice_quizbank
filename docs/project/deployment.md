# Production Deployment

This Flask application must run on a Python-capable host; GitHub Pages cannot host its Flask backend.

## Render deployment (manual dashboard setup)

The repository intentionally does not include `render.yaml`; a teammate will configure the Render service and create the public URL from the team's Render account.

1. Sign in to the team's Render account.
2. Create a new **Web Service** and connect this repository.
3. Select the `main` branch.
4. Choose the Docker runtime so Render builds the image using the repository's `Dockerfile`.
5. Add the environment variable `SECRET_KEY` using a secure generated value. Do not commit a real secret.
6. Add a persistent disk and mount it at `/var/data`.
7. Set `DATABASE_PATH=/var/data/quiz_bank.db`.
8. Create the service and wait until it becomes Live, then copy the generated public URL.
9. Test signup/login, TA question creation/submission, instructor review/publishing, student quiz generation/submission, results and history.
10. Verify persistence by creating test data, redeploying, and checking that the data remains.

## Persistence and security

- `SECRET_KEY` must be a long, private value configured in the hosting provider. Never commit it.
- `DATABASE_PATH=/var/data/quiz_bank.db` must point to the mounted persistent disk.
- Keep the persistent disk attached to the service.
- Do not use Flask's development server or enable debug mode in production.

## Local Docker smoke test

```bash
docker build -t practice-question-bank .
docker run --rm -p 8000:8000 \
  -e SECRET_KEY="replace-with-a-long-random-secret" \
  -e DATABASE_PATH=/var/data/quiz_bank.db \
  -v pqb-data:/var/data \
  practice-question-bank
```

GitHub Actions builds the image and checks that the Flask login route responds. This is a container smoke test, not proof that a public production deployment exists.

## Deployment evidence

- Public URL: TO COMPLETE AFTER DEPLOYMENT
- Deployment date / commit: TO COMPLETE
- Persistent-disk verification: TO COMPLETE
- End-to-end deployed test evidence: TO COMPLETE
