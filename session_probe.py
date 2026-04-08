from __future__ import annotations

import json
import os
import sys
import urllib.request
from contextlib import closing

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

DEBUG_ADDRESS = os.environ.get("LINKEDIN_CHROME_DEBUG_ADDRESS", "127.0.0.1:9222")


def fetch_json(url: str):
    with closing(urllib.request.urlopen(url, timeout=3)) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> int:
    version_url = f"http://{DEBUG_ADDRESS}/json/version"
    try:
        version = fetch_json(version_url)
    except Exception as exc:
        print(f"Could not reach Chrome remote debugging at {DEBUG_ADDRESS}: {exc}")
        print("Start Chrome with --remote-debugging-port=9222 and try again.")
        return 2

    print("Connected to Chrome:")
    print(json.dumps(version, indent=2))

    options = Options()
    options.add_experimental_option("debuggerAddress", DEBUG_ADDRESS)

    driver = webdriver.Chrome(options=options)
    try:
        print(f"Current URL: {driver.current_url}")
        print(f"Title: {driver.title}")
        driver.get("https://www.linkedin.com/feed/")
        print(f"After navigation: {driver.current_url}")
        print(f"Title: {driver.title}")
        if "linkedin.com" in driver.current_url:
            print("LinkedIn appears reachable in the attached Chrome session.")
        return 0
    finally:
        driver.quit()


if __name__ == "__main__":
    sys.exit(main())
