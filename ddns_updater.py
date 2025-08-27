import json
import os
import argparse
import importlib.util
import requests
from flask import Flask, request

CONFIG_PATH = "config.json"
PROVIDERS_DIR = "providers"


# ---- Load configuration ----
def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


# ---- Get public IP ----
def get_public_ip():
    try:
        return requests.get("https://api.ipify.org").text.strip()
    except Exception as e:
        print(f"Error retrieving public IP: {e}")
        return None


# ---- Dynamically load providers from 'providers/' folder ----
def load_providers():
    providers = {}
    for filename in os.listdir(PROVIDERS_DIR):
        if filename.endswith(".py") and filename != "__init__.py":
            name = filename[:-3]
            path = os.path.join(PROVIDERS_DIR, filename)
            spec = importlib.util.spec_from_file_location(name, path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if hasattr(module, "update"):
                providers[name.lower()] = module.update
    return providers


# ---- Update all providers ----
def update_all(ip=None):
    config = load_config()
    if not ip:
        ip = get_public_ip()
    if not ip:
        print("Failed to obtain public IP.")
        return

    print(f"Using IP: {ip}")

    providers_funcs = load_providers()
    for account in config["providers"]:
        provider_type = account.get("provider").lower()
        handler = providers_funcs.get(provider_type)
        if handler:
            print(f"[INFO] Updating provider '{provider_type}'...")
            handler(ip, account)
        else:
            print(f"[ERROR] Provider not found: {provider_type}")


# ---- WebServer mode ----
def run_webserver():
    config = load_config()
    app = Flask(__name__)

    @app.route("/update", methods=["GET"])
    def update_via_web():
        ip = request.args.get("ip") or get_public_ip()
        update_all(ip)
        return f"Update completed with IP {ip}", 200

    port = config.get("webserver_port", 8080)
    print(f"Starting webserver on port {port}...")
    app.run(host="0.0.0.0", port=port)


# ---- MAIN ----
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="DDNS Updater")
    parser.add_argument("--webserver", action="store_true", help="Start in webserver mode")
    parser.add_argument("--ip", type=str, help="IP address to use for updating providers")
    args = parser.parse_args()

    if args.webserver:
        run_webserver()
    else:
        update_all(args.ip)
