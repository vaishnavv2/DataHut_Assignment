import scrapy


class MnsDressesSpider(scrapy.Spider):
    name = "mns_dresses"
    allowed_domains = ["www.marksandspencer.com"]
    start_urls = ["https://www.marksandspencer.com"]

    def parse(self, response):
        pass
