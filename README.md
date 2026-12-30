# Selenium Scraping Examples (Python & Node.js)

![Python 3.10 or newer badge](https://img.shields.io/badge/python-3.10+-blue) ![Node.js 22.23.4 or newer badge](https://img.shields.io/badge/node.js-22.23.4+-green) ![Selenium 4.36 badge](https://img.shields.io/badge/selenium-4.36+-blueviolet)

[![HasData, the web scraping API some examples call](banner.png)](https://hasdata.com/?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-using-selenium-python&utm_content=selenium-scraping-readme)

This repo contains working **Selenium examples** for web scraping in **Python** and **Node.js**.  
It covers everything from driver setup, navigation, waits, element extraction, downloads, network/proxy management, to scaling strategies (Grid) and async scraping.

`23_hasdata_async_example.py` sends concurrent requests to the [HasData Web Scraping API](https://hasdata.com/apis/web-scraping-api?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-using-selenium-python&utm_content=selenium-scraping-readme-link) and reads the extracted fields from `aiResponse`.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-using-selenium-python&utm_content=selenium-scraping-readme-link) · [AI extraction documentation](https://docs.hasdata.com/apis/web-scraping-api/llm-extraction?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-using-selenium-python&utm_content=selenium-scraping-readme-link)

## Table of Contents

1. [Requirements](#requirements)  
2. [Project Structure](#project-structure)  
3. [Python Selenium Examples](#python-selenium-examples)  
4. [Node.js Selenium Examples](#nodejs-selenium-examples)   
5. [Notes](#notes)
6. [More Resources](#-more-resources)


## Requirements

Use Python 3.10+ or Node.js 22.23.4+ (or 24.22.1+) and install Chrome. Run these commands from the repository root for your language.

```bash
python -m pip install selenium requests aiohttp
python Python/04_options_headless.py
```

```bash
npm install selenium-webdriver
node NodeJS/03_options_headless.js
```

For Python example 23, set `api_key` in the script before running it. Python example 20 sends its last request through a proxy at `127.0.0.1:8000`, example 21 needs a running Selenium Grid, and example 22 needs Scrapy (`python -m pip install scrapy`, then `scrapy runspider Python/22_scrapy_integration.py`). Node.js example 11 requires a proxy.

## Project Structure

The two folders mirror each other where the topic allows it.

```
selenium-scraping/
│
├── Python/
│   ├── 01_install_selenium.md
│   ├── 02_driver_initialization.py
│   ├── 03_context_manager.py
│   ├── 04_options_headless.py
│   ├── 05_prefs_and_cdp.py
│   ├── 06_navigation.py
│   ├── 07_locators_and_find.py
│   ├── 08_shadow_dom.py
│   ├── 09_data_extraction.py
│   ├── 10_lists_and_tables.py
│   ├── 11_export_csv_json.py
│   ├── 12_waits_and_sync.py
│   ├── 13_stale_handling.py
│   ├── 14_interactions.py
│   ├── 15_scrolling.py
│   ├── 16_tabs_frames_alerts.py
│   ├── 17_sessions_and_auth.py
│   ├── 18_downloads_and_monitoring.py
│   ├── 19_debugging_and_logging.py
│   ├── 20_network_and_proxy.py
│   ├── 21_grid_examples.py
│   ├── 22_scrapy_integration.py
│   └── 23_hasdata_async_example.py
│
├── NodeJS/
│   ├── 01_install_selenium.md
│   ├── 02_launch_browser.js
│   ├── 03_options_headless.js
│   ├── 04_block_resources_cdp.js
│   ├── 05_navigation_and_locators.js
│   ├── 06_shadow_dom.js
│   ├── 07_data_extraction.js
│   ├── 08_tables_and_export.js
│   ├── 09_waits_and_retry.js
│   ├── 10_downloads_and_monitoring.js
│   └── 11_proxy_and_stealth.js
│
├── studies/
│   ├── config-cost/
│   ├── proxy-auth/
│   └── scrolling/
│
├── banner.png
└── README.md
```

In Python example 02, run only the block for the browser you have installed.

## Python Selenium Examples

The browser examples use **selenium 4+**:

| Script | What it does |
|---|---|
| `02_driver_initialization.py` | Chrome/Firefox/Edge/Safari drivers |
| `03_context_manager.py` | auto-quit with context manager |
| `04_options_headless.py` | headless mode, window size, user-agent |
| `05_prefs_and_cdp.py` | prefs and CDP commands |
| `06_navigation.py` | get, refresh, back, forward |
| `07_locators_and_find.py` | By API, find_element(s) |
| `08_shadow_dom.py` | accessing shadow root |
| `09_data_extraction.py` | element.text normalization, get_attribute |
| `10_lists_and_tables.py` | scrape lists and tables |
| `11_export_csv_json.py` | CSV/JSON export |
| `12_waits_and_sync.py` | implicit vs explicit waits |
| `13_stale_handling.py` | StaleElementReferenceException |
| `14_interactions.py` | clicks, send_keys, forms |
| `15_scrolling.py` | scrollIntoView, infinite scroll |
| `16_tabs_frames_alerts.py` | tabs, iframes, alerts |
| `17_sessions_and_auth.py` | login and cookies |
| `18_downloads_and_monitoring.py` | auto-download, monitor completion |
| `19_debugging_and_logging.py` | screenshots, logs |
| `20_network_and_proxy.py` | CDP blocking, network log, proxies |
| `21_grid_examples.py` | Selenium Grid remote driver examples |
| `22_scrapy_integration.py` | Scrapy with a Selenium downloader middleware |
| `23_hasdata_async_example.py` | async scraping example |

---

## Node.js Selenium Examples

All examples use **selenium-webdriver**:

| Script | What it does |
|---|---|
| `02_launch_browser.js` | Chrome driver |
| `03_options_headless.js` | headless mode, options, window size |
| `04_block_resources_cdp.js` | CDP commands to block images/fonts |
| `05_navigation_and_locators.js` | get, click, locators |
| `06_shadow_dom.js` | access shadow DOM via getShadowRoot() |
| `07_data_extraction.js` | text, attributes extraction |
| `08_tables_and_export.js` | build CSV/JSON from scraped data |
| `09_waits_and_retry.js` | explicit waits and retry |
| `10_downloads_and_monitoring.js` | download handling |
| `11_proxy_and_stealth.js` | proxies, stealth patterns |

Examples 04 and 10 use Chrome DevTools Protocol commands through Selenium.

## Studies

The `studies/` folder holds three measurements from our article work, each with the script and its raw results.

`studies/proxy-auth/` drives Chrome through a local Basic-auth proxy five different ways and records where each route breaks (Selenium 4.47, headless, the JSON carries the verdict per method; selenium-wire was not installed for that run, so its row is an import error rather than a measurement). The short version is that most classic recipes fail in headless mode, which is exactly why the article walks through the ones that hold.

`studies/config-cost/` prices eight Selenium configurations on one scenario, 20 runs each. Headless saves half a second to element against headed (2.35 s vs 2.91 s median), CDP blocking cuts transfer from 317 KB to 272 KB, and `undetected-chromedriver` pays 8.8 s cold start against 1.4 s for plain Chrome. The sannysoft rows land at 1 failed headed, 4 headless, 3 for `undetected-chromedriver`.

`studies/scrolling/` measures five scroll methods on an infinite-scroll page. Full-jump methods (`scrollTo`, `scrollIntoView`, the END key) load 100 items in about 27 seconds where step methods (`scrollBy`, `ActionChains`) stall at 50 in over 42, and the raw per-step series is in the results file.

## Disclaimer

These examples are for **educational purposes** only. Learn more about [the legality of web scraping](https://hasdata.com/blog/is-web-scraping-legal?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-using-selenium-python&utm_content=selenium-scraping-readme).


## Notes

* Use context managers in Python to avoid leftover browser processes.
* CDP features work best with Chrome/Chromium.
* For large-scale scraping, consider Selenium Grid or Scrapy integration.
* Adapt the snippets to your own scraping tasks.

## 📎 More Resources

* [The Complete Guide to Web Scraping with Selenium in Python](https://hasdata.com/blog/web-scraping-using-selenium-python?utm_source=github&utm_medium=syndication&utm_campaign=web-scraping-using-selenium-python&utm_content=selenium-scraping-readme), the tutorial these scripts follow
* [Join the community on Discord](https://hasdata.com/join-discord)

* [Star this repo if helpful ⭐](https://github.com/HasData/selenium-scraping)
