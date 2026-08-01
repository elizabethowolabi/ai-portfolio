# Deployment Notes

This service is a standard ASGI app, so it can be deployed either to Vercel
(serverless) or AWS. Notes on both approaches below.

## Option A: Vercel (serverless)

Vercel supports Python via its `@vercel/python` runtime. Steps:

1. Add a `vercel.json`:
   ```json
   {
     "builds": [{ "src": "main.py", "use": "@vercel/python" }],
     "routes": [{ "src": "/(.*)", "dest": "main.py" }]
   }
   ```
2. Set `GEMINI_API_KEY` as an environment variable in the Vercel project
   settings (never commit it to the repo).
3. Note: SQLite doesn't persist across serverless invocations on Vercel
   (ephemeral filesystem), so for a real deployment here you'd swap
   `database.py` to a hosted DB (e.g. Supabase/Postgres, or Vercel's own
   KV/Postgres offering) — good to call out in an interview as a
   known limitation of the current local setup.

## Option B: AWS

Simplest path for a small FastAPI service:

- **AWS Elastic Beanstalk** — deploys the app almost as-is with minimal
  config; good for a small service like this one.
- **AWS Lambda + API Gateway** (via `Mangum` adapter) — wrap the FastAPI
  app with `Mangum(app)` and deploy as a Lambda; pairs well with a
  managed DB like RDS or DynamoDB instead of local SQLite.
- Store `GEMINI_API_KEY` in **AWS Secrets Manager** or as an encrypted
  environment variable, not in code.

## What I'd do with more time

Actually deploy this (not just document it) to Vercel or an AWS free-tier
instance, and swap SQLite for a small hosted Postgres instance so
history persists reliably.
