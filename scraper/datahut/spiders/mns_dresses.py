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
		product_url=response.url

		price=response.css('div[class*="product-intro_priceWrapper"] ::text').getall()
		currency=price[0][0]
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

		breadcrumb=response.css('li[class*="breadcrumb_listItem__"] ::text').getall()
		breadcrumb='>'.join(breadcrumb)

		promotions=response.css('button[class*="promo-messaging_button"] span::text').getall()
		if len(promotions)!=0:
			promotion_description=promotions[0]
		else:
			promotion_description=None

		colour=response.css('p[class*="selector-group_legend"] span::text').getall()[1]
		product_code=response.css('p[class="media-0_textXs__ZzHWu"] ::text').getall()[1]
		description=response.css('div[class*="product-supporting-info_aboutThisStyle"] p[class="media-0_textSm__Q52Mz"] ::text').get()
		image_urls=response.css('div[class*="zoomable-image_root"] img::attr(srcset)').getall()
		fit_and_style=response.xpath('//p[contains(text(), "Fit and style")]/following-sibling::div//p[contains(@class, "product-details_dimension")]/text()').getall()
		fit_and_style = ', '.join(fit_and_style)
		composition=response.css('div[class*="product-details_compositionContainer"] p[class="media-0_textSm__Q52Mz"]::text').get()
		care=response.css('p[class*="product-details_careText"] ::text').getall()
		care = ', '.join(care)

		yield{
			"product_url":product_url,
			"product_name": product_name,
			"regular_price": regular_price,
                        "selling_price": selling_price,
			"promotion_description": promotion_description,
			"color": colour,
			"breadcrumb": breadcrumb,
			"brand_name": brand_name,
			"currency": currency,
			"social_label": social_label,
			"product_code": product_code,
			"description": description,
			"image_url": image_urls,
			"fit and style": fit_and_style,
			"composition": composition,
			"care": care
		}
	
