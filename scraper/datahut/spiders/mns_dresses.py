import scrapy


class MnsDressesSpider(scrapy.Spider):
	name = "mns_dresses"
	allowed_domains = ["www.marksandspencer.com"]
	start_urls = ["https://www.marksandspencer.com/l/women/dresses"]

	def parse(self, response):
		product_links=response.css('a[class*="product-card_"] ::attr(href)').getall()
		product_links=product_links[:5]
		for link in product_links:
			product_url=response.urljoin(link)
			yield scrapy.Request(
			product_url,
			callback=self.parse_product)

	def parse_product(self,response):
		brand_name=response.css('div[class*="product-intro_left"] p::text').get()
		social_label=response.css('div[class*="product-intro_right"] span::text').get()
		product_name=response.css('div[class*="product-intro_afterBrand"] h2::text').get()
		price=response.css('div[class*="product-intro_priceWrapper"] ::text').getall()
		price = [p.replace('£', '').strip() for p in price]
		if  len(price)>1:
			regular_price=float(price[0])
			selling_price=float(price[1])
		elif len(price)==1:
			selling_price=float(price[0])
			regular_price=selling_price
		else:
			selling_price=None
			regular_price=None
		yield{
			"brand_name": brand_name,
			"social_label": social_label,
			"product_name": product_name,
			"regular_price": regular_price,
			"selling_price": selling_price,
		}
