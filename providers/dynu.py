import requests
import hashlib


def update(ip, account):
    """
    Update Dynu:
    - API key (default)
    - or username + password (plain, MD5 o SHA1)
    """
    if "api_key" in account:
        headers = {"API-Key": account["api_key"]}
        for domain in account["domains"]:
            url = "https://api.dynu.com/nic/update"
            payload = {"hostname": domain, "myip": ip}
            try:
                r = requests.post(url, data=payload, headers=headers)
                print(f"[Dynu] {domain} (API Key): {r.text}")
            except Exception as e:
                print(f"[Dynu] Error: {domain}: {e}")
    elif "username" in account and "password" in account:
        username = account["username"]
        password = account["password"]
        hash_type = account.get("hash", "plain").lower()  # "plain", "md5", "sha1"

        if hash_type == "md5":
            password = hashlib.md5(password.encode()).hexdigest()
        elif hash_type == "sha1":
            password = hashlib.sha1(password.encode()).hexdigest()
        # altrimenti plain text

        for domain in account["domains"]:
            url = f"https://api.dynu.com/nic/update?hostname={domain}&myip={ip}"
            try:
                r = requests.get(url, auth=(username, password))
                print(f"[Dynu] {domain} (user {username}, hash={hash_type}): {r.text}")
            except Exception as e:
                print(f"[Dynu] Error: {domain}: {e}")
    else:
        print("[Dynu] Error: account non configurato correttamente")
