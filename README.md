# linkedin-job-automation

**LinkedIn job search automation using Selenium and Chrome remote debugging.**

Automate LinkedIn Easy Apply workflows with Selenium. Reuses your existing Chrome session via remote debugging — no need to manage credentials or deal with LinkedIn detection.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat&logo=selenium&logoColor=white)
![Chrome RDP](https://img.shields.io/badge/Chrome_RDP-4285F4?style=flat&logo=googlechrome&logoColor=white)

---

## Why Chrome Remote Debugging?

Traditional Selenium automation on LinkedIn is fragile — the site detects automation and blocks it. Remote debugging reuses your real browser session, eliminating that problem entirely.

---

## Setup

**1. Launch Chrome with remote debugging enabled:**

```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --remote-debugging-port=9222 \
  --user-data-dir=/tmp/chrome-debug

# Linux
google-chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug

# Windows
"C:\Program Files\Google\Chrome\Application\chrome.exe" ^
  --remote-debugging-port=9222 ^
  --user-data-dir=%TEMP%\chrome-debug
```

**2. Log into LinkedIn manually in that Chrome instance**

**3. Run the automation:**

```bash
pip install -r requirements.txt
python linkedin_easy_apply.py --keywords "AI Engineer" --location "New York, NY"
```

---

## Usage

```python
from linkedin_easy_apply import search_easy_apply, apply_jobs

driver = build_driver()  # connects to Chrome RDP at 127.0.0.1:9222
ensure_logged_in(driver)
search_easy_apply(driver, "Product Manager", "San Francisco, CA")
apply_jobs(driver, max_applications=10)
```

---

## Environment Variables

```bash
# Chrome remote debugging address (default: 127.0.0.1:9222)
LINKEDIN_CHROME_DEBUG_ADDRESS=127.0.0.1:9222

# Wait timeout for element visibility (default: 10 seconds)
LINKEDIN_WAIT_SECONDS=10
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Browser Automation | Selenium WebDriver |
| Session Reuse | Chrome Remote Debugging Protocol |
| Job Search | LinkedIn Easy Apply |

---

## Ethics

This tool automates job applications for **legitimate job seeking**. Use responsibly:
- Apply to jobs you're actually interested in
- Don't spam or apply to unsuitable roles
- Respect LinkedIn's terms of service
- Consider rate limiting to avoid detection

---

## License

MIT
