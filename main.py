from pathlib import Path

from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings

from quotes_toscrape.spiders.quotes_spider import QuotesSpider


def run():
    output_dir = Path(__file__).resolve().parent / "hw-mongodb-rabbit" / "data"

    settings = get_project_settings()
    settings.setmodule("quotes_toscrape.settings")
    settings.set("JSON_OUTPUT_DIR", str(output_dir))

    process = CrawlerProcess(settings)
    process.crawl(QuotesSpider)
    process.start()

    print(f"Scraping finished. JSON files saved to: {output_dir}")


if __name__ == "__main__":
    run()
