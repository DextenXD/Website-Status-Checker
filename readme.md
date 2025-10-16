# Website Uptime Checker

A simple Python script to monitor website uptime with retries, logging, and Discord notifications.

---

## Features

- Checks if a website is online at regular intervals.
- Retries failed requests up to 3 times.
- Logs all failures to a local `error_log` file.
- Sends notifications to a Discord channel via webhook when a website goes offline.
- Prints status updates in the console.

---

## Requirements

- Python 3.8+
- `requests` library

Install dependencies:

```bash
pip install requests
```

---

## setup

1. Clone the repository or download the scripts.
2. Create a discord webhook and place the URL inside `notif.py > WEBHOOK_URL`.

## Usage
1. Enter the full url when promted `"https://example.com"`
2. The script will check the site every 45 seconds by default.
3. If the site goes down:
    * Logs the failure to `error.log`.
    * Sends a Discord notifcation.

# Configuration
* WEBHOOK URL -> Set your discord webhook URL in `notif.py`.
* time.sleep(45) -> Change the interval between checks,
* max_retries -> Change the number of retry attempts for failed requests.
