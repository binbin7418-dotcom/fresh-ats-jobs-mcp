# Get Greenhouse, Lever and Ashby jobs in one API call

Normalized jobs from Greenhouse, Lever and Ashby in one schema: id, title, company, location, department, url, posted_at, source, remote, description.

**Try it:** [RapidAPI — Test Endpoint](https://rapidapi.com/binbin7418/api/fresh-ats-jobs-api-greenhouse-lever-ashby-19) · [Apify Actor — Try for free](https://apify.com/bin_ai_tools/jobs-search-by-ats) · [RapidAPI tutorial](https://rapidapi.com/binbin7418/api/fresh-ats-jobs-api-greenhouse-lever-ashby-19/tutorials/get-greenhouse%2C-lever-and-ashby-jobs-in-one-api-call)

## Real example (2026-12-30)
`GET /jobs?source=greenhouse&board=stripe` → HTTP 200, `total_jobs: 720`. First job: id `8138044`, "AI Deployment Engineer, Growth", Seattle, Washington, department Growth, https://stripe.com/jobs/search?gh_jid=8138044

Change `source` to `lever` or `ashby` and `board` to any company slug; the schema stays identical.

## Pricing
RapidAPI PRO $19/mo for 3,000 jobs/mo, then $0.01/job; free BASIC to test. Apify: $2 per 1,000 results.
