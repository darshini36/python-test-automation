import requests
import time
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


websites = [
    "https://www.google.com",
    "https://www.github.com",
    "https://example.com"
]

print("Running Website Tests...\n")

for site in websites:
    try:
        start = time.time()
        for i in range(3):
            try:
                response = requests.get(site, timeout=5, verify=False)
                break
            except:
                print(f"{site} | Retrying...")

        end =time.time()

        response_time = round(end - start, 2)

        if response.status_code == 200:
            status = "PASS"
        else:
            status = "FAIL"

        print(f"{site} | {status} | {response_time}s")

    except Exception as e:
        print(f"{site} | ERROR: {e}")