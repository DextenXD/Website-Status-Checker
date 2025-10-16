import requests

WEBHOOK_URL = "" # Enter your discord webhook if needed

def send_discord_notif(message):
  if not WEBHOOK_URL:
      return
  
  data = {"content": message}
  try:
    requests.post(WEBHOOK_URL, json=data)
  except Exception as e:
    print(f"Failed to send webhook: {e}")