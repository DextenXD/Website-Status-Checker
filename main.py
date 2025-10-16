import requests
import datetime
import time

from notif import send_discord_notif


def url():
    while True:
        print("Please enter your url")
        url = input()

        try:
            requests.get(url)
            return url
        except:
            print("Url invallid try again")


def main():
    my_url = url()
    print("checker is running")
    while True:
        time.sleep(45) # Change the interval between checks
        try:
            max_retries = 3
            attempt = 0
            success = False
            while attempt < max_retries: 
              try:
                r = requests.get(my_url, timeout=3)
                if r.status_code == 200:
                    success = True
                    print(f"{datetime.datetime.now()}: {my_url} is online")
                    break
                else:
                    attempt +=1
                    time.sleep(1)
              except Exception as e:
                  attempt += 1
                  time.sleep(1)
            if not success:
                with open("error_log", "a") as f:
                  print(f"{datetime.datetime.now()}: {my_url} is offline after {max_retries} retries")
                  f.write(f"{datetime.datetime.now()}: Connection Failed for {my_url}\n")
                  send_discord_notif(f"{my_url} is offline as of {datetime.datetime.now()} after {max_retries} retries.")


        except Exception as e:
            print("Error:", e)
            with open("error_log", "a") as f:
                f.write(f"{datetime.datetime.now()}: {e} for {my_url}\n")

if __name__ == "__main__":
  main()
