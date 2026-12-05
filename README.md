# WordPress Auto Publisher

A complete Python application for extracting articles from multiple websites, publishing clean posts to **WordPress.org** via the **WordPress REST API**, and automatically scheduling teasers (half of the article + link in the first comment) to **SmarterQueue**.

---

## Key Features

- **Multi-Site & Multi-Page Extraction**: Uses a 3-layer extraction pipeline (`trafilatura` → `readability-lxml` → semantic `BeautifulSoup` fallback) and automatically follows article pagination (`?page=2`, `/2/`, `.page-links`, `rel="next"`) to combine split stories into one post.
- **Clean WordPress Output**:
  - Preserves headings (`h2`–`h4`), paragraphs, lists, and formatting.
  - Strips all external hyperlinks from the article body while keeping the text.
  - Removes common boilerplate/disclaimers (e.g., *"Disclaimer: This content is intended for entertainment purposes only..."*, *"Read more:"*, *"Related posts:"*).
  - Automatically detects UTF-8 content to prevent character encoding corruption.
- **Images & Featured Image Deduplication**: Downloads relevant images, uploads them to the WordPress Media Library, sets the **Featured Image**, and removes the duplicate featured image from the article body.
- **SEO & Smart Categories**: Generates a clean ~155-character WordPress `excerpt` and supports keyword-based WordPress category rules (e.g. `recipe,kitchen=2;story,family=1`).
- **Duplicate Protection & Error Resilience**: SQLite database (`data/publisher.db`) normalizes URLs (stripping `utm_*`, `fbclid`, `www`) and hashes article content so duplicates are skipped and failed links are logged without stopping the queue.
- **1-Click WordPress + SmarterQueue Automation**:
  - Automatically publishes new links in parallel, scans your live SmarterQueue Queue across all categories, picks the **first next free hourly slot**, and schedules the first half of the article + WordPress link in the **First Comment** (with an optional toggle to include the featured image).
- **Security Hardening**: SSRF guard blocking private/local IPs, 5 MB HTML / 15 MB image download caps, CSRF Origin checks on local `/api/*` endpoints, and security response headers.

---

## 1. WordPress Setup

You can authenticate with WordPress using either:
- **Application Passwords** (built into WordPress under **Users → Profile → Application Passwords**), or
- **JWT Authentication for WP REST API** (recommended if your hosting provider blocks Basic Auth headers — set `WP_AUTH_MODE=jwt` in `.env`).

---

## 2. Quick Installation (Windows)

1. Install **Python 3.12+** from [python.org](https://www.python.org/downloads/) (make sure **"Add python.exe to PATH"** is checked).
2. Double-click **`instaliraj.bat`** to create `.venv`, install all dependencies, install Playwright Chromium, and generate `.env`.
3. Open `.env` and fill in your WordPress credentials:
   ```env
   WP_SITE_URL=https://your-site.com
   WP_USERNAME=your_username
   WP_APP_PASSWORD=your_application_password_or_jwt_password
   WP_AUTH_MODE=app_password
   ```
4. Double-click **`pokreni.bat`** and open **http://127.0.0.1:5000** in your browser.

---

## 3. Manual Installation (Windows / Linux / macOS)

```bash
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Linux / macOS:
# source .venv/bin/activate

pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env
```

### Run Commands
```bash
# Test WordPress REST API connection
python main.py --test-wp

# Start Web UI + background scheduler
python main.py

# Start Web UI only (no background scheduler)
python main.py --no-scheduler

# Publish one queued article and exit (CLI mode)
python main.py --publish-one
```

---

## 4. Running Tests

```bash
pytest -v
```
