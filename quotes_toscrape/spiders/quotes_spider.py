import scrapy


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["http://quotes.toscrape.com/"]

    def parse(self, response):
        for quote in response.css("div.quote"):
            author_name = quote.css("small.author::text").get(default="").strip()
            author_href = quote.css("span a::attr(href)").get()

            yield {
                "item_type": "quote",
                "tags": quote.css("a.tag::text").getall(),
                "author": author_name,
                "quote": quote.css("span.text::text").get(default="").strip(),
            }

            if author_href:
                yield response.follow(author_href, callback=self.parse_author)

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_author(self, response):
        description = " ".join(
            part.strip()
            for part in response.css("div.author-description::text").getall()
            if part.strip()
        )

        yield {
            "item_type": "author",
            "fullname": response.css("h3.author-title::text").get(default="").strip(),
            "born_date": response.css("span.author-born-date::text").get(default="").strip(),
            "born_location": response.css("span.author-born-location::text").get(default="").strip(),
            "description": description,
        }
