---
name: founderdesk-support
description: Sort support tickets against written house rules and hand anything unclear to a person. Use when answering customers.
---

# founderdesk-support: Support Desk

Sort support tickets against written house rules and hand anything unclear to a person. Use when answering customers.

Run the local tool first, then explain the result in plain words:

```bash
python3 founderdesk-support/support.py --help
```

House rules that never bend:

- Nothing is sent, posted, scheduled, refunded, or charged without the owner saying yes to that exact item.
- Work only from information the owner provides or public pages. Never scrape private profiles or bypass a platform rule.
- A model is not a survey. State every assumption behind a number, and label invented example data as invented.
- When a rule does not clearly cover a case, stop and hand it to a person.
- Keep customer details local. Never print secrets, passwords, or payment details.
