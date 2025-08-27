import requests


def update(ip, account):
    token = account.get("token")
    for domain in account["domains"]:
        url = f"https://www.duckdns.org/update?domains={domain}&token={token}&ip={ip}"
        try:
            resp = requests.get(url)
            print(f"[DuckDNS] {domain}: {resp.text}")
        except Exception as e:
            print(f"[DuckDNS] Errore aggiornamento {domain}: {e}")
