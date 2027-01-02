# Get Greenhouse, Lever and Ashby jobs in one API call

Normalized jobs from a board you already know, in one schema: `id`, `title`, `company`, `location`, `department`, `url`, `apply_url`, `posted_at`, `source`, `remote`, `description`. This API does **not** auto-discover boards, and there is no server-side keyword filter — fetch a known board, then filter locally.

**Try it (single entry point):** [RapidAPI — Fresh ATS Jobs API](https://rapidapi.com/binbin7418/api/fresh-ats-jobs-api-greenhouse-lever-ashby-19)

## Small-board example you can reproduce within the free quota

Sampled 2026-12-30 22:52 (Asia/Shanghai) from the public Greenhouse source for Discord (`boards-api.greenhouse.io/v1/boards/discord/jobs`, raw ATS source — not an API self-test): **26 open jobs** (`meta.total: 26`).

Billing unit: **1 returned job = 1 unit**. The free BASIC plan includes 100 jobs/month, so this board fits only if you still have at least 26 units left this month. Check your remaining balance on RapidAPI before calling — if it is below the board size, the call will not be free. Truncating or filtering results on your side does **not** reduce billing: you are billed for the board's full `total`, not for the rows you keep.

Copyable request (paste your own RapidAPI key; never share it):

```bash
curl "https://fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com/v1/jobs?url=https%3A%2F%2Fboards.greenhouse.io%2Fdiscord" \
  -H "x-rapidapi-host: fresh-ats-jobs-api-greenhouse-lever-ashby-19.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```

First 3 jobs on that board at sampling time (titles/locations/dates only, from the public source):

1. Account Executive, Media & Entertainment — Los Angeles Metropolitan Area or New York City Metropolitan Area — posted 2026-11-19
2. Account Executive (Restaurants, CPG & Retail) — Chicago, IL / Los Angeles, CA / New York, NY — posted 2026-12-22
3. Associate Commercial Counsel — San Francisco Bay Area — posted 2026-11-03

## Track new postings with two snapshots

1. Call the board once and save the set of `apply_url` values — that first call is your baseline.
2. Call again later and diff the normalized `apply_url` set against the baseline (keep the full original URL; strip only known tracking parameters, and do not strip `gh_jid`, which may identify the job). Added URLs are first seen in the later snapshot; removed URLs are no longer listed on that board at that time. Neither proves when a role opened or why it disappeared.
3. Each snapshot call is billed by the board's full job count at that moment, so pick a small board and a sane interval.

## Pricing

RapidAPI BASIC: free, 100 jobs/month. PRO: $19/mo for 3,000 jobs/month, then $0.01/job. A large board (hundreds of jobs) will exceed the free quota in one call — start with a small board like the one above.

## Feedback

If a board fails or counts look wrong, open an issue in this repo with the board type (Greenhouse/Lever/Ashby), the board slug, the job count you saw, and the error message. **Never paste your API key.**


## Hiring Signals & Public Company Contacts — pilot

Already track a list of employers? Start with one known Greenhouse, Lever or Ashby board. Save the first snapshot as your baseline. Compare the next snapshot by application URL to identify roles you haven't seen before.

Our internal sample paired Stripe’s **Account Executive, AI Sales** listing with a public company sales address. That's a general company contact, not a hiring manager. Other companies returned no public email. An MX check cannot confirm delivery.

For the pilot, tell us your board type and whether you'd like daily changes or a weekly digest in Sheets. Use the existing ATS trial above to test the job feed. The combined workflow is still in testing. Please don't post API keys or private contact lists.
