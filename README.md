# ease-aeo-audit

A free check of whether a website can be read and cited by AI answer engines such as ChatGPT, Gemini, Perplexity and Google's AI answers.

It looks at the technical side of a site, which is the part you can fix. It does not ask any AI engine anything, and it does not promise a ranking or a mention. Treat the result as a snapshot.

## What it checks

1. AI crawler access in robots.txt (GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Google-Extended, ClaudeBot, Bingbot)
2. Whether the page content is readable without running JavaScript
3. Structured data (schema.org JSON-LD) for the business
4. Contact details in plain text
5. sitemap.xml
6. Page basics: HTTPS, title, meta description, one H1
7. Whether the homepage links to pages that answer buyer questions (fees, FAQ, services, team)
8. llms.txt (optional, a minor signal)

## Use

Python 3.8 or newer. No packages to install.

    python3 aeo_audit.py https://yourfirm.com
    python3 aeo_audit.py https://yourfirm.com --json

Each check returns pass, partial or fail with the evidence. Fix the fails first.

## Limits

- It reads the homepage and a few standard files. It does not crawl the whole site.
- The contact and buyer-question checks are simple text matches and can miss things.
- A pass does not mean AI will recommend you. It means nothing technical is in the way.

## Want it fixed for you?

ease is a done-for-you AI visibility service for professional services firms. Run the free scan at https://www.ease-ai.co.uk.

ease is a trading name of Allheart Ltd, company number 17507374.

## Licence

MIT. See LICENSE.
