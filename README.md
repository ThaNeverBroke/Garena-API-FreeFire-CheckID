# 🎯 Garena Free Fire CheckID (Unofficial API)

🕹️ **Garena Free Fire CheckID** — a simple and powerful Python script that verifies Free Fire player IDs across all regions using Garena’s public endpoint.  
Built for developers, researchers, and testers who need fast ID lookups or want to integrate Free Fire account validation in their own systems.

> ⚠️ **Disclaimer:** This is an **unofficial API**.  
> Use it only for educational, research, or authorized testing purposes.  
> This project is not affiliated with or endorsed by Garena.

---

## ✨ Features

✅ Check Free Fire player ID instantly  
✅ Returns nickname, region, avatar, and open_id  
✅ Detects invalid IDs and captcha (Datadome) responses  
✅ Simple to use — no login, no token required  
✅ Works with all regions (SG, MY, PH, ID, TH, etc.)  
✅ Easy to integrate into your own API or bot  

---

## 📁 Files

| File | Description |
|------|--------------|
| `main.py` | Core Python script to check Free Fire ID |
| `README.md` | Project documentation (this file) |
| `examples.json` | Example API responses (optional) |
| `requirements.txt` | Dependencies list (optional, `requests`) |

---

## 🧠 Requirements

- Python **3.8+**
- `requests` library  

Install dependency:
```bash
pip install requests

Or use:

pip install -r requirements.txt


---

⚙️ Configuration

Before running, open main.py and edit these settings at the top:

API_URL = "https://shop.garena.my/api/auth/player_id_login"
APP_ID = 100067
COOKIE_HEADER = "region=MY; datadome=YOUR_DATADOME_COOKIE; session_key=YOUR_SESSION_KEY"
PROXY_URL = None
TIMEOUT = 15

🧩 COOKIE_HEADER — add your Datadome/session cookie if required
🌐 PROXY_URL — optional proxy (e.g., "http://1.2.3.4:8080")
⏱️ TIMEOUT — network timeout in seconds

> ⚠️ Never commit or share real cookies or session keys publicly!




---

🚀 Usage

Run directly from terminal:

python main.py

Example output:

{
  "status": "success",
  "raw": {
    "img_url": "https://cdn-gop.garenanow.com/gop/app/0000/100/067/icon.png",
    "region": "SG",
    "nickname": "FB:ㅤ@GMRemyX",
    "open_id": "9ddfed5848c307865de96ff2755f6e55"
  },
  "http_status": 200
}

Or import into your own code:

from main import check_player_id

result = check_player_id("12345678")
print(result)


---

📦 Example Responses

✅ Success

{
  "img_url": "https://cdn-gop.garenanow.com/gop/app/0000/100/067/icon.png",
  "region": "SG",
  "nickname": "FB:ㅤ@GMRemyX",
  "open_id": "9ddfed5848c307865de96ff2755f6e55"
}

❌ Invalid ID

{
  "error": "invalid_id"
}

🔒 Captcha / Datadome

{
  "url": "https://geo.captcha-delivery.com/captcha/?initialCid=...&referer=..."
}


---

🧩 How It Works

1. Sends a POST request to https://shop.garena.my/api/auth/player_id_login


2. Includes app_id and login_id in the JSON body


3. Returns:
✅ Player details if valid
❌ "error": "invalid_id" for wrong IDs
🔒 Captcha URL when Datadome protection is triggered




---

🧱 Example Repo Structure

📦 FreeFire-ID-Checker
 ┣ 📜 main.py
 ┣ 📜 README.md
 ┣ 📜 examples.json
 ┗ 📜 requirements.txt


---

🛡️ Security & Ethics

⚠️ Use responsibly.
This script is for testing, educational, and integration research only.

🚫 Don’t abuse or spam the API
🔐 Don’t expose real cookies or tokens
⚖️ Respect Garena’s Terms of Service


---

🤝 Contributing

Pull requests are welcome!
If you improve region detection, error handling, or add multi-API support — feel free to contribute.
Just remember not to include any real credentials or Datadome cookies in commits.


---

📜 License

MIT License
Copyright © 2025 Thy Sitha (CamRapidSecure)
Use freely, but please give proper credit.


---

📞 Contact

👤 Author: Thy Sitha
🏷️ Organization: CamRapidSecure.com
💬 Telegram: @THANEVERBROKK
🧠 Providing unofficial game APIs for over 150+ games
💡 Including top-up APIs: SmileOne, Unipin, Midasbuy, MobaPay, and more!


---

> 💬 If you need a full working API with Datadome bypass and global region support, contact me on Telegram.



🎮 Enjoy building smarter game tools with CamRapidSecure!
