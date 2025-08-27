import requests


def update(ip, account):
    username = account.get("username")
    password = account.get("password")
    for domain in account["domains"]:
        url = f"https://dynupdate.no-ip.com/nic/update?hostname={domain}&myip={ip}"
        try:
            resp = requests.get(url, auth=(username, password))
            print(f"[No-IP] {domain}: {resp.text}")
        except Exception as e:
            print(f"[No-IP] Errore aggiornamento {domain}: {e}")
