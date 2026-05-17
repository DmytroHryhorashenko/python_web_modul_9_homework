import json
from pathlib import Path


class JsonExportPipeline:
    def open_spider(self, spider):
        self.quotes = []
        self.authors = {}
        self.output_dir = Path(spider.settings.get("JSON_OUTPUT_DIR", "data"))

    def process_item(self, item, spider):
        if item.get("item_type") == "author":
            self.authors[item["fullname"]] = {
                "fullname": item["fullname"],
                "born_date": item["born_date"],
                "born_location": item["born_location"],
                "description": item["description"],
            }
        else:
            self.quotes.append(
                {
                    "tags": item["tags"],
                    "author": item["author"],
                    "quote": item["quote"],
                }
            )
        return item

    def close_spider(self, spider):
        self.output_dir.mkdir(parents=True, exist_ok=True)

        quotes_path = self.output_dir / "quotes.json"
        authors_path = self.output_dir / "authors.json"

        with quotes_path.open("w", encoding="utf-8") as f:
            json.dump(self.quotes, f, ensure_ascii=False, indent=2)

        authors_list = sorted(self.authors.values(), key=lambda a: a["fullname"])
        with authors_path.open("w", encoding="utf-8") as f:
            json.dump(authors_list, f, ensure_ascii=False, indent=2)

        spider.logger.info("Saved %d quotes to %s", len(self.quotes), quotes_path)
        spider.logger.info("Saved %d authors to %s", len(authors_list), authors_path)
