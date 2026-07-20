# Nyay Sahayak — AI Legal Assistant (India)

A Flask web app that helps people understand legal situations in plain
language — what the law says, what rights they have, and what concrete
steps to take — powered by Claude for the reasoning and explanations.

> ⚠️ **This is a general-information tool, not a law firm.** It does not
> replace a licensed advocate for anything serious or high-stakes. It
> always points users to free legal aid (NALSA, 15100) and emergency
> numbers where relevant.

## What it does

- **Landing page** with 8 common legal topic areas (Police & FIR, Women's
  Safety, Consumer Rights, Tenant & Property, Employment, Cyber Crime,
  Family Law, Criminal Law Basics) and a always-visible emergency helpline
  register (police, women's helpline, cybercrime, child helpline, free
  legal aid, etc.) that works even if the AI backend is unavailable.
- **Chat consultation page** where a person describes their situation and
  gets a structured answer: what's going on, the relevant law (with
  section numbers), concrete next steps, documents to gather, who to
  contact, relevant timelines, and when to actually hire a lawyer.
- **Current legal framework**: the assistant is instructed to reason using
  India's current criminal codes — the Bharatiya Nyaya Sanhita (BNS),
  Bharatiya Nagarik Suraksha Sanhita (BNSS), and Bharatiya Sakshya
  Adhiniyam (BSA), which replaced the IPC/CrPC/Evidence Act on 1 July
  2024 — while still referencing the old IPC section numbers people
  commonly search for.

## Project structure

```
legal-assistant/
├── app.py              # Flask routes
├── config.py            # env-based configuration
├── ai_client.py          # Claude API call + the legal-assistant system prompt
├── legal_data.py          # topic categories, sample questions, emergency numbers
├── requirements.txt
├── .env.example
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── chat.html
│   └── 404.html
└── static/
    ├── css/style.css
    └── js/chat.js
```

## Setup

1. **Install dependencies** (Python 3.10+ recommended):
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure your API key**:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and set `ANTHROPIC_API_KEY` to a key from
   https://console.anthropic.com/. Optionally change `CLAUDE_MODEL`
   (defaults to `claude-sonnet-5`) and `FLASK_SECRET_KEY`.

3. **Run it**:
   ```bash
   python app.py
   ```
   Then open http://localhost:5000 in your browser.

   Without an API key set, the site still works — the landing page,
   topic guides, and emergency numbers are all static — but the chat
   will show a message asking you to configure the key instead of an
   AI answer.

## How the AI behaves

The full behavior contract lives in `ai_client.py` (`SYSTEM_PROMPT`). In short, it's told to:

- Structure answers as: situation summary → relevant law → what you can
  do right now → evidence to gather → where to go/who to contact →
  timelines → when to get a lawyer.
- Lead with emergency numbers first if someone describes an active
  danger (violence, threats, abuse).
- Cite current BNS/BNSS/BSA sections and note the old IPC/CrPC
  equivalents alongside them.
- Never claim to be a licensed advocate or give a definitive verdict on
  someone's specific case — it explicitly recommends free legal aid
  (NALSA / District Legal Services Authority, 15100) or a private lawyer
  when a situation actually calls for one.
- Refuse to help anyone evade the law, destroy evidence, or intimidate
  another person.

You can tune tone, structure, or scope by editing that one prompt.

## Extending it

Some natural next steps if you want to take this further:

- **Persistence**: store conversations per user (e.g. with Flask-Login +
  a database) instead of the current stateless, client-held history.
- **State-specific detail**: rent control, land records, and some labour
  rules vary by state — you could add a state selector and pass it into
  the system prompt.
- **Document templates**: generate draft complaint letters, RTI
  applications, or consumer complaint drafts as a follow-up action.
- **Lawyer/DLSA directory**: integrate a real directory API so "where to
  go" can return an actual nearby office instead of just a helpline
  number.
- **Rate limiting / abuse protection**: add per-IP rate limiting on
  `/api/chat` before deploying publicly, since each message is a paid
  API call.

## Disclaimer

This tool provides general legal information about Indian law for
educational purposes. It is not a substitute for advice from a licensed
advocate who can review the specific facts of a case. Laws referenced
may change; verify anything time-sensitive or high-stakes independently.
