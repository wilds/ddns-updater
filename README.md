# DDNS Updater

A simple Python-based Dynamic DNS (DDNS) updater that supports multiple providers (e.g., **No-IP**, **Dynu**, **DuckDNS**) and can run in **CLI mode** or as a **web server** using Flask. The architecture is modular, so adding new providers is as easy as creating a new Python file in the `providers/` folder that implements a common interface.

---

## ✅ Features
- Update multiple domains across multiple providers
- Support for different credentials per domain
- Modular architecture: add a new provider by dropping a file in `providers/`
- Two modes of execution:
  - **CLI mode**: update all configured domains and exit
  - **Web server mode**: update domains via HTTP GET request
- Support for passing IP:
  - Automatically detected using `https://api.ipify.org`
  - Manually via CLI argument
  - Via HTTP GET parameter in web mode
- Configurable web server port

---

## 🛠 Requirements
- Python 3.8+
- Install dependencies with:
  ```bash
  pip install -r requirements.txt
  ```

### `requirements.txt`
```
flask
requests
```

---

## 📂 Project Structure
```
ddns-updater/
│
├── main.py              # Main entry point
├── config.json          # Configuration file
├── requirements.txt     # Python dependencies
└── providers/           # Folder with provider-specific implementations
    ├── __init__.py
    ├── noip.py
    ├── dynu.py
    └── duckdns.py
```

---

## ⚙️ Configuration (`config.json`)
Example configuration:
```json
{
  "webserver_port": 8080,
  "providers": [
    {
      "provider": "noip",
      "username": "your_noip_user",
      "password": "your_noip_password",
      "domains": ["example1.ddns.net", "example2.ddns.net"]
    },
    {
      "provider": "dynu",
      "username": "your_dynu_user",
      "password": "your_dynu_password_md5",
      "hash": "md5",
      "domains": ["example.dynu.net"]
    },
    {
      "provider": "duckdns",
      "token": "your_duckdns_token",
      "domains": ["example1.duckdns.org", "example2.duckdns.org"]
    }
  ]
}
```

---

## ▶️ Usage

### **CLI Mode**
Update all configured domains and exit:
```bash
python main.py
```

Update all domains using a specific IP:
```bash
python main.py --ip 123.123.123.123
```

---

### **Web Server Mode**
Start the web server:
```bash
python main.py --webserver
```

Update IP via HTTP GET request:
```
http://<your-server>:8080/update?ip=123.123.123.123
```

If `ip` parameter is not provided, the public IP will be auto-detected.

---

## ➕ Adding a New Provider
1. Create a new file in the `providers/` folder, e.g., `customprovider.py`.
2. Implement the `update(ip, account)` function:
   ```python
   import requests

   def update(ip, account):
       # account contains all fields from config.json for this provider
       domains = account.get("domains", [])
       for domain in domains:
           # Example API request
           print(f"Updating {domain} on CustomProvider to {ip}")
   ```
3. Add provider info to `config.json` under `"providers"`.

---

## ⚠️ Warning
This project uses Flask's development server for web mode. **Do NOT use it in production**. For production, use a proper WSGI server like **Gunicorn** or **uWSGI**.
