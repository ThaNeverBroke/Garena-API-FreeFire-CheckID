# Garena-API-FreeFire-CheckID
This is a free and open-source unofficial API for checking Garena Free Fire player IDs. It allows you to validate player information such as nickname, region, and level instantly by sending a simple HTTP request. Useful for top-up platforms, reseller systems, and automation bots that require user verification before purchase.

# Garena Free Fire CheckID (Unofficial)

🕹️ **Garena Free Fire CheckID** — Minimal, unofficial Free Fire player ID checker that calls Garena's `player_id_login` endpoint.  
This repository contains a single-file Python script to quickly verify whether a Free Fire player ID exists and to return basic player info (nickname, region, avatar) when available.

> ⚠️ **Important:** This project is **unofficial** and provided for development, testing, and authorized pentesting only. Do **not** use it for abuse, unauthorized scraping, account takeover, or any activity that violates Garena’s Terms of Service or applicable laws.

---

## Table of Contents

- [Features](#features)  
- [Files](#files)  
- [Requirements](#requirements)  
- [Installation](#installation)  
- [Configuration](#configuration)  
- [Usage](#usage)  
- [Example Request & Responses](#example-request--responses)  
- [How it works (brief)](#how-it-works-brief)  
- [Security & Ethics](#security--ethics)  
- [Contributing](#contributing)  
- [License](#license)  
- [Contact](#contact)

---

## Features

- Minimal single-file Python script to check Free Fire `login_id` against Garena's endpoint.
- Detects three common outcomes:
  - **Success**: returns `img_url`, `region`, `nickname`, `open_id`.
  - **Invalid**: returns `{"error": "invalid_id"}`.
  - **Captcha/Datadome**: returns a captcha URL when protective measures trigger.
- Easy to configure Cookies (Datadome/session) and optional proxy support.

---

## Files

- `check_ffid_simple.py` — Minimal Python script (edit config at top).
- `README.md` — This file.
- `examples.json` *(optional)* — Example responses (success/invalid/captcha).
- `requirements.txt` *(optional)* — `requests` dependency.
- `.gitignore`, `LICENSE` *(recommended)*.

---

## Requirements

- Python 3.8+
- `requests` library

Install `requests`:

```bash
pip install requests
