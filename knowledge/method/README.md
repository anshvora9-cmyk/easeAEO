# Method

This is how an easeAEO audit works, written so you can run it with a spreadsheet and a few browser tabs.

## 1. Decide what you are measuring

AI assistants do three different things with a business, and they matter in this order.

| Outcome | What it means | Why it matters |
| --- | --- | --- |
| Recommended | The answer names you as a pick for the question | This is what brings enquiries |
| Cited | The answer lists a page on your site as a source | It shows AI reads you, and sends visitors |
| Mentioned | Your name appears, often in a long list | It is the weakest signal |

Count all three, and report them separately. A business can be mentioned often and recommended rarely. That gap is the finding.

## 2. Build the question set

Write 20 to 30 questions in the buyer's own words. A buyer does not type your category name. They type the problem, the trigger and the constraint.

Split the set across five kinds.

| Kind | Example for a firm | Example for software |
| --- | --- | --- |
| Discovery | "best corporate finance advisers in Manchester" | "best invoicing tool for freelancers" |
| Specific | "who advises on a management buyout of a 40 person company" | "invoicing tool that handles VAT in the UK" |
| Comparison | "firm A vs firm B", "alternatives to firm A" | "tool A vs tool B", "alternatives to tool A" |
| Price and process | "how much does a due diligence review cost" | "tool A pricing for five users" |
| Trust | "is firm A any good" | "is tool A reliable" |

Keep trust questions and anything with your own name out of the score. They test reputation, not visibility. Run them anyway, since wrong facts show up there.

Vary the wording. Two buyers asking the same thing use different words, and engines answer them differently.

## 3. Collect the answers

Run each question in a fresh session with no history and no mention of the business. Use at least two engines. Record the full answer and the sources it shows.

Answers change between runs. For the five questions that matter most, take three samples per engine. If the business is named in one sample out of three, count it as inconsistent, not as visible.

Say which engines you ran and when. An engine you did not run is "not run", not a guess.

## 4. Score

For each answer, record whether you were mentioned, cited and recommended, and where you appeared. Then work out:

- Mention, citation and recommendation rates, per engine and in total.
- Share of voice: your mentions as a share of all business mentions in all answers.
- The five businesses named most often, and the ten domains cited most often.
- The questions where no business is recommended. These are open ground.

Do the arithmetic in a script or a spreadsheet. Do not estimate it.

## 5. Find out why competitors win

The businesses AI names are rarely the biggest. They are the ones with pages that answer the question directly, and with proof on sites AI already reads. For the top three, check:

- The pages AI cites for them, and what those pages answer.
- Where they appear on the lists, directories and forum threads that rank for the same questions.
- How clearly their own site states what they do, for whom and where.

Then find the same three things for yourself.

## 6. Check the site

The site check has two layers.

**Access.** Can the crawlers read you at all? Look at robots.txt for each AI crawler, at whether a firewall blocks them anyway, and at whether your name, services and location are in the raw HTML without scripts. The script in this repo does the first and third. The second needs a request that names a crawler in the user agent.

**Clarity.** Does the page say who you are for, what you do, where, and what it costs, in plain text? Is there structured data that says the same? Do the address and phone match across the places they appear?

## 7. Check what AI says is true

Read each answer that mentions you. Compare each claim to your live site. Wrong prices, wrong locations, services you stopped offering and mix-ups with another company all show up here. Trace each wrong claim to the page it probably came from, since fixing the source fixes the answer.

## 8. Rank the fixes

Each fix needs evidence, an effort and a type. Rank them by effect divided by effort. In practice the order is usually the same: wrong facts and blocked crawlers first, then pages that answer the buyer questions where no business is recommended, then listings and profiles, then outreach.

## 9. Rerun

Keep the question list, the scoring sheet and the date. After the fixes ship, run the same questions again. Wait at least a few weeks. Engines take time to pick up changes, and one run is a snapshot.

## Avoid fooling yourself

- One good answer is not a trend. Use samples.
- A change in one engine does not carry over to the others.
- If you only test questions you already win, the score is meaningless. Include the hard ones.
- Do not test with your own logged-in history. It changes the answer.
- A technical score is not a visibility score. Passing the site check removes obstacles. It does not create a recommendation.
