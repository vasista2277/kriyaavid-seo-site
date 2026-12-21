# KRIYAAVID SEO research and to-do — 21 Dec 2026

Sources read in full (transcripts): Julian Goldie SEO, "NEW Google Search Console Update Is INSANE!" (youtu.be/wiPANWp5vn0, 17:36) and "Google's NEW Core Update Changes EVERYTHING!" (youtu.be/m9duzozU9cA, 19 Dec 2026). Every material claim below was checked against Google primary sources, not taken from the videos.

## Verified facts (Google primary sources)

1. Search Console, 4 Dec 2026 (developers.google.com/search/blog/2026/12/search-generative-ai-insights): (a) Insights gains query groups with impression share, rolling out gradually to a subset of properties; (b) generative AI reports on Search and Discover now include clicks and CTR; (c) generative AI reporting extends to platform properties (Instagram, TikTok, X, YouTube); (d) property groups are created automatically when an account has at least two verified properties, aggregating Search, Discover and generative AI data.
2. Search Console API gained generative AI data on 9 Dec 2026, so the first video's "the API does not give you this" was already out of date when checked.
3. Status dashboard (status.search.google.com/summary): December 2026 core update started 24 Nov 2026 and ran 23 days 19 hours (so it completed around 18 Dec, not "released 2 Dec" as the second video says); December 2026 spam update started 8 Dec and ran 1 day 4 hours; a January 2027 core update was announced 16 Dec 2026 as informational, with no rollout date given.
4. Google's generative AI optimisation guide (developers.google.com/search/docs/fundamentals/ai-optimization-guide): no special schema, AI text files or "chunking" are needed; llms.txt receives no special treatment; scaled content abuse and inauthentic mentions remain spam-policy violations.

## KRIYAAVID baseline measured 21 Dec 2026

- Only one verified Search Console property: https://vasista2277.github.io/kriyaavid-seo-site/ — therefore no property group can exist yet, and Insights shows no query groups.
- Generative AI on Search (3 months, data 15-19 Dec): 0 clicks, 14 impressions, 0% CTR. Pages cited: homepage 9, /locations/ 3, /atl-tinkering-lab-india/ 2, /composite-skill-lab/ 2, /iot-lab-for-schools/ 2, /atl-tinkering-lab/ 1, /composite-skill-lab-karnataka/ 1. The report itself is live; there is nothing to switch on.
- Performance on Search (3 months): 10 clicks, 68 impressions, 14.7% CTR, average position 14.6. Visible non-brand queries: "best composite skill lab in bangalore" 0 clicks / 8 impressions, "composite skill lab cost" 0/2, "skill lab in schools" 0/1 — a page-2 problem, not a CTR problem.
- Insights: no clicks in the last 28 days. Indexing: 14 pages indexed, 0 not indexed; breadcrumbs 14 valid; HTTPS 15 valid.
- Sitemap: Search Console showed "Couldn't fetch" although sitemap.xml was live (50 URLs after the 21 Dec canonical-merge batch). Resubmitted twice on 21 Dec; Google confirmed "Sitemap submitted successfully". Check again on 28 Dec; do not resubmit daily.
- Platform properties: the signed-in Google account's YouTube channel is not the KRIYAAVID channel, so it was deliberately NOT added. Instagram/X @kriyaavid and YouTube @KRIYAAVID were not linked because no social sign-in changes were authorised. Until at least one genuine KRIYAAVID platform property is verified under the same Google account, there is no property group.
- robots.txt and llms.txt sit under the /kriyaavid-seo-site/ subpath. Google only reads robots.txt at the host root, so the subpath file has no effect on Googlebot; llms.txt gets no special treatment either way. A custom domain would fix the robots.txt issue and brand trust in one move.

## Implemented on 21 Dec 2026

- [x] Both transcripts read in full and corrected against Google primary sources.
- [x] Generative AI report, Insights and property list verified directly in Search Console.
- [x] Live sitemap.xml resubmitted after the canonical-merge batch deployed (Actions run 85 succeeded).
- [x] Non-brand YouTube channel not added; no social accounts linked.
- [x] This report committed to the repository.

## To-do (legitimate only — no bought links, mentions, reviews or citations)

### This week
- [ ] 28 Dec: confirm sitemap status changed from "Couldn't fetch", discovered pages approaches 50, indexed count rises above 14.
- [ ] Decide on a custom domain — it enables a root robots.txt, a Domain property and credible brand citations. Redirect GitHub Pages URLs if adopted.
- [ ] Owner decision: verify ONE genuine platform property (YouTube @KRIYAAVID, or Instagram/X @kriyaavid) in the same Google account as the website to unlock the automatic property group. Requires the owner to sign in — not done here.
- [ ] Keep the 21 Dec canonical merges stable through the January 2027 core update; publish no new near-duplicate city/intent pages. Each remaining page needs a distinct intent with first-hand evidence (real lab photos, named schools with permission, dated installations, itemised costs).

### Content that earns citations
- [ ] "Best composite skill lab in Bangalore" (8 impressions, 0 clicks): strengthen /best-composite-skill-lab-provider-bengaluru/ with verifiable proof — installation count, school names with permission, photos, warranty and AMC terms — instead of superlatives.
- [ ] Cost intent: publish an itemised, dated price table (equipment, installation, training, AMC) on /composite-skill-lab-cost/ with a last-updated date.
- [ ] Named author/reviewer bylines with real credentials and last-updated dates on money pages; keep Organisation/LocalBusiness schema consistent with the Google Business Profile.
- [ ] One free asset schools will cite: a CBSE composite skill lab compliance checklist mapped to the official circular, promoted to school associations — earned mentions only.

### Measurement routine (weekly, 15 minutes)
- [ ] Generative AI report: clicks, impressions, CTR, cited pages — log against the 0 / 14 / 0% baseline.
- [ ] Performance: track the three visible non-brand queries from position ~14 towards page 1; watch for query groups in Insights.
- [ ] After the January 2027 core update completes, compare 28 days before/after before changing anything.
- [ ] For API reporting, use the Search Console API generative AI data added 9 Dec 2026.

## Explicitly rejected from the videos

Buying backlinks, "AI citations", reviews or mentions; PBNs; scaled AI city pages; llms.txt/schema "hacks"; treating the property group as a ranking factor (reporting only); adding unrelated social properties to inflate the group.
