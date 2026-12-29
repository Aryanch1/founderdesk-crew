# FounderDesk Crew

A Claude skill pack by Aryanmouli Cherupalli.

Six original skills for a solo founder or small team: model likely buyers before spending, pull apart a rival campaign from public material, plan social posts that wait for approval, track leads with a hard stop on no, sort support tickets against written house rules, and one help skill that lists every command.

Free and MIT licensed. No signup and no API key. The tools are plain Python 3.8 or newer, run on your own machine, and work offline on information you provide.

## What is inside

| Command | What you get |
| --- | --- |
| `/founderdesk-customers` | Customer Room: likely buyers, fair price, biggest objection |
| `/founderdesk-rival` | Rival Teardown: campaign signals and honest gaps |
| `/founderdesk-social` | Social Desk: a week of draft posts |
| `/founderdesk-leads` | Lead Ledger: approval gated outreach tracking |
| `/founderdesk-support` | Support Desk: ticket sorting against house rules |
| `/founderdesk-help` | Every command in one place |

## Quick start

Copy the `founderdesk-*` folders into your skills folder, keeping them next to each other. Or run the tools directly:

```bash
python3 founderdesk-customers/customers.py --price 49 --pain 7 --reach 1000
python3 founderdesk-rival/rival.py "Free trial. Trusted by 500 customers. Get started for $29."
python3 founderdesk-social/social.py --brand "Your Brand"
python3 founderdesk-leads/leads.py
python3 founderdesk-support/support.py "Where is my shipping status?"
```

## Honest limits

Nothing sends, posts, refunds, or charges on its own. The owner approves every message, post, and money decision. The customer model is arithmetic on assumptions it prints back to you; it is not a survey and never replaces talking to real buyers. Rival work uses public pages and material you paste in only. Lead outreach is drafted for a person to send; platform rules against automated messaging and profile scraping still apply. Support drafts follow your written rules, and anything unclear goes to a person.

Example names and numbers in the tools and tests are invented.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The suite runs offline on invented data.

MIT licensed. Copyright (c) 2026 Aryanmouli Cherupalli.

A Claude skill by Aryanmouli Cherupalli.
