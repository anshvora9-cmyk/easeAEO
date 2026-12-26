# Common findings checklist

Work down this list in order. Each item takes minutes to check and most take under an hour to fix.

## Access

1. **robots.txt blocks AI crawlers.** Open `/robots.txt`. A blanket `Disallow: /` under `User-agent: *` blocks them all. Look for GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Google-Extended, ClaudeBot and Bingbot. Allow the ones you want reading you.
2. **A firewall blocks them anyway.** Some CDNs and security plugins refuse crawlers that robots.txt allows. Request your homepage with a crawler name in the user agent and check you get the page, not an error or a challenge.
3. **Your content needs JavaScript.** Fetch the raw HTML of your homepage and a service page. If your name, services and location are missing until scripts run, many crawlers will not see them. Render the text on the server.
4. **No sitemap.** Check `/sitemap.xml` exists and lists your service or product pages.

## Clarity

5. **The homepage does not say what you do and where.** The first heading should say what you sell, for whom, and where, in plain words. A slogan does not count.
6. **Prices are hidden.** If buyers ask AI what you cost and your site gives no figure or range, AI quotes someone else. Where a price cannot be public, give a plain description of what drives it and what a typical engagement looks like.
7. **Contact details are in an image or a script.** Put the address and phone in text on the page.
8. **No structured data.** Add schema.org JSON-LD for your business: name, address, phone, area served, opening hours and links to your profiles. Add `FAQPage` where a page answers questions.
9. **Missing title, description or heading.** Each page needs a title, a meta description and one H1 that matches its job.

## Answers

10. **No page answers the buyer question.** Pick the questions where no business is recommended, or a competitor is. Write one page for each. See [buyer-question pages](buyer-question-pages.md).
11. **No honest comparison pages.** Buyers ask "X vs Y". If you have no page, AI uses a competitor's page about you. See [comparison pages](comparison-pages.md).
12. **Wrong facts in answers.** Fix the source page. See [fixing wrong facts](fixing-wrong-facts.md).

## Proof off your site

13. **Missing from the lists AI cites.** Check which directories, review sites and "best of" lists appear as sources in the answers. If you are not on them, get listed with a full profile and current details.

## After the fixes

Rerun the same questions after a few weeks. See the [method](../method/README.md).
