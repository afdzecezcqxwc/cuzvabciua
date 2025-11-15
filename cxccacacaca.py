
import requests
import time

API_KEY = "abc123XYZ456DEF789ghi0"
WALLET = "CebUM66kfu2wdEA2Ew4J6EwB8hdKN9Sm24CKfoP4FvAp"
TELEGRAM_TOKEN = "8476780317:AAHH4mERFKj6y4K1EqmqbUNO924U1fNNI8w"
CHAT_ID = "6207338066"

url = f"https://api.helius.xyz/v0/addresses/{WALLET}/transactions?api-key={API_KEY}"
dernieres_tx = set()

while True:
    try:
        r = requests.get(url)
        if r.status_code != 200:
            print("Erreur API:", r.text)
            time.sleep(5)
            continue

        data = r.json()

        for tx in data:
            sig = tx.get("signature")
            if not sig or sig in dernieres_tx:
                continue

            message = f"🔥 Nouvelle transaction !\nSignature: {sig}"
            # Envoie Telegram via requests
            telegram_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
            payload = {"chat_id": CHAT_ID, "text": message}
            requests.post(telegram_url, data=payload)

            dernieres_tx.add(sig)

    except Exception as e:
        print("Erreur:", e)

    time.sleep(5)
