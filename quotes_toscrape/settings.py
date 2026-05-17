BOT_NAME = "quotes_toscrape"

SPIDER_MODULES = ["quotes_toscrape.spiders"]
NEWSPIDER_MODULE = "quotes_toscrape.spiders"

ROBOTSTXT_OBEY = True
REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"

ITEM_PIPELINES = {
    "quotes_toscrape.pipelines.JsonExportPipeline": 300,
}
