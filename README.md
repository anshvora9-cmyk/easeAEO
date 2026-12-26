# easeAEO

A free, open-source way to find out whether AI assistants name your business, and what to change when they don't. It covers professional services firms (law, accountancy, corporate finance, consulting, advisory) and software products.

The repo has three parts:

1. **A script** that checks your site for the technical reasons AI assistants skip it. It runs in a few seconds and needs no packages.
2. **A skill** for your coding agent. It runs a full audit by hand: the questions your buyers ask, the answers AI gives, a score, and a ranked fix list.
3. **A knowledge base** with the method, playbooks and a case study, so you can do all of it without the skill.

No API keys, no paid tools, no dashboard. MIT licensed.

## The script

```bash
python3 aeo_audit.py https://yourfirm.com
```

Add `--json` for machine-readable output. It needs Python 3.8 or newer and nothing else. It reads your homepage and a few standard files, then scores you out of 8.

| Check | What it looks at |
| --- | --- |
| AI crawler access | Whether robots.txt lets the main AI crawlers in |
| Readable without JavaScript | Whether your name, services and location are in the raw HTML |
| Structured data | Whether schema.org JSON-LD describes your business |
| Contact details | Whether address and phone are plain text on the page |
| Sitemap | Whether sitemap.xml exists and lists your pages |
| Page basics | HTTPS, title, meta description and one H1 |
| Buyer-question pages | Whether you link to pages that answer what buyers ask |
| llms.txt | Optional. Counts as a small plus, not a requirement |

A full score does not mean AI will recommend you. It means nothing technical is in the way.

## The skill

The skill lives in [`skills/easeaeo/SKILL.md`](skills/easeaeo/SKILL.md). Point your coding agent at it and ask for an audit of your site. It works through ten steps.

| Step | What happens |
| --- | --- |
| Setup | Asks for your site, whether you are a firm or a software product, your market and three competitors |
| Site | Runs the script and reads the results |
| Questions | Writes 20 to 30 questions your buyers ask AI, split by buyer, location, service and budget. Branded questions stay out of the score |
| Answers | Gets answers from the engines. Your agent answers some, and you paste the rest from ChatGPT, Gemini, Perplexity and Google AI |
| Score | Counts mentions, citations and real recommendations, plus your share of voice against each competitor |
| Accuracy | Checks what AI says about your services and prices against your live site |
| Why competitors win | Compares the pages and lists AI cites for them against yours |
| Software extras | For software products: tests whether a coding agent can find, recommend and install you from your docs |
| Fixes | A ranked list where each fix points to its evidence, then drafts of the pages and emails you ask for |
| Rerun | Saves everything so you can ask the same questions after you ship and see what moved |

The skill does not call any AI engine by itself. Where it needs an answer from an engine, it gives you the question to paste and waits for you to paste the answer back. It will say plainly which engines you did and did not run.

## The knowledge base

Everything in [`knowledge/`](knowledge/README.md) works without the skill.

| Folder | What is in it |
| --- | --- |
| [`knowledge/method/`](knowledge/method/README.md) | How to build the question set, score answers, check your site, find the competitors AI picks and track change |
| [`knowledge/playbooks/`](knowledge/playbooks/README.md) | Checklists and how-tos: common findings, buyer-question pages, comparison pages, fixing wrong facts, and one playbook each for professional services firms and software products |
| [`knowledge/case-studies/`](knowledge/case-studies/README.md) | What we found when we ran the script on nine UK corporate finance firms |

If you only have an hour, start with the [common findings checklist](knowledge/playbooks/common-findings-checklist.md).

## What this does not do

It is one careful pass. It does not run hundreds of questions on a schedule, collect answers from the engines for you, keep a history, or make the fixes on your site. That is the work [ease](https://ease-ai.co.uk) does for professional services firms: it tracks what AI says about you each month, researches why, and makes the changes with your approval.

ease made this repo. The link above is the only promotion in it.

## Contributing

Issues and pull requests are welcome. Good ones fix the method, add a check, add a playbook, or correct something that changed in an engine. Keep examples anonymous unless the company has agreed to be named.

## Licence

MIT.

ease is a trading name of Allheart Ltd, company number 17507374.
