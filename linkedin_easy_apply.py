from __future__ import annotations

import argparse
import os
import sys
import time
from dataclasses import dataclass

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

DEBUG_ADDRESS = os.environ.get("LINKEDIN_CHROME_DEBUG_ADDRESS", "127.0.0.1:9222")
WAIT_SECONDS = int(os.environ.get("LINKEDIN_WAIT_SECONDS", "10"))


@dataclass
class JobResult:
    title: str
    company: str
    status: str
    note: str


def build_driver() -> webdriver.Chrome:
    options = Options()
    options.add_experimental_option("debuggerAddress", DEBUG_ADDRESS)
    return webdriver.Chrome(options=options)


def wait(driver, seconds=WAIT_SECONDS):
    return WebDriverWait(driver, seconds)


def ensure_logged_in(driver) -> None:
    driver.get("https://www.linkedin.com/jobs/")
    time.sleep(2)
    if "login" in driver.current_url or "signin" in driver.current_url:
        raise RuntimeError("Chrome session is not logged into LinkedIn.")


def search_easy_apply(driver, keywords: str, location: str) -> None:
    driver.get("https://www.linkedin.com/jobs/search/")
    w = wait(driver)
    keyword_box = w.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[aria-label='Search by title, skill, or company']")))
    keyword_box.clear()
    keyword_box.send_keys(keywords)

    location_box = driver.find_element(By.CSS_SELECTOR, "input[aria-label='City, state, or zip code']")
    location_box.clear()
    location_box.send_keys(location)
    location_box.submit()
    time.sleep(4)

    # Try to click Easy Apply filter if present.
    try:
        easy_apply = driver.find_element(By.XPATH, "//button[contains(., 'Easy Apply')]")
        easy_apply.click()
        time.sleep(3)
    except NoSuchElementException:
        pass


def collect_job_cards(driver, limit: int):
    cards = driver.find_elements(By.CSS_SELECTOR, ".job-card-container, li.scaffold-layout__list-item")
    return cards[:limit]


def read_card_text(card):
    text = card.text.strip().splitlines()
    title = text[0] if text else "Unknown title"
    company = text[1] if len(text) > 1 else "Unknown company"
    return title, company


def main() -> int:
    parser = argparse.ArgumentParser(description="Prototype LinkedIn Easy Apply runner")
    parser.add_argument("--keywords", default="implementation consultant")
    parser.add_argument("--location", default="United States")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    driver = build_driver()
    results: list[JobResult] = []
    try:
        ensure_logged_in(driver)
        search_easy_apply(driver, args.keywords, args.location)
        cards = collect_job_cards(driver, args.limit)
        print(f"Found {len(cards)} visible cards")
        for idx, card in enumerate(cards, start=1):
            title, company = read_card_text(card)
            results.append(JobResult(title=title, company=company, status="DISCOVERED", note="Prototype capture only"))
            print(f"[{idx}] {title} — {company}")
        if args.dry_run:
            print("Dry run only; not attempting apply flow.")
            return 0
        print("Non-dry-run apply flow not implemented yet; this script currently validates session reuse and job discovery.")
        return 0
    except TimeoutException as exc:
        print(f"Timeout while interacting with LinkedIn: {exc}")
        return 2
    except Exception as exc:
        print(f"Run failed: {exc}")
        return 1
    finally:
        driver.quit()


if __name__ == "__main__":
    sys.exit(main())
