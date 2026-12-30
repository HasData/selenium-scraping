# Example of a Scrapy spider that renders pages with Selenium.
# scrapy-selenium is no longer maintained and cannot start a driver on Selenium 4.10+,
# so a small downloader middleware does the same job here.
# Run: scrapy runspider Python/22_scrapy_integration.py -O titles.json
import scrapy
from scrapy import signals
from scrapy.http import HtmlResponse
from selenium import webdriver


class SeleniumMiddleware:
    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        self.driver = webdriver.Chrome(options=options)

    @classmethod
    def from_crawler(cls, crawler):
        middleware = cls()
        crawler.signals.connect(middleware.spider_closed, signal=signals.spider_closed)
        return middleware

    def process_request(self, request, spider=None):
        # Load the page in Chrome and hand the rendered HTML back to Scrapy
        self.driver.get(request.url)
        return HtmlResponse(
            url=self.driver.current_url,
            body=self.driver.page_source,
            encoding="utf-8",
            request=request,
        )

    def spider_closed(self):
        self.driver.quit()


class MySpider(scrapy.Spider):
    name = "selenium_spider"
    start_urls = ["https://example.com"]
    custom_settings = {
        "DOWNLOADER_MIDDLEWARES": {SeleniumMiddleware: 800},
    }

    def parse(self, response):
        title = response.css("h1::text").get()
        yield {"title": title}
