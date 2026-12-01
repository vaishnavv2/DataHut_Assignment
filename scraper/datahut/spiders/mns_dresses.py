import scrapy


class MnsDressesSpider(scrapy.Spider):
    name = "mns_dresses"
    allowed_domains = ["www.marksandspencer.com"]
    start_urls = ["https://www.marksandspencer.com/l/women/dresses"]
    def parse(self, response):
        product_links=response.xpath('//div[starts-with(@data-tagg, "product-card-")]//a/@href').getall()
        for link in product_links:
            product_url=response.urljoin(link)
            yield scrapy.Request(
                product_url,
                callback=self.parse_product)
        next_page = response.xpath('//a[@aria-label="Next page"]/@href').get()
        if next_page:
            yield scrapy.Request(
                response.urljoin(next_page),
                callback=self.parse
                )
    def parse_product(self,response):
        brand_name=response.xpath('//div[contains(@class,"product-intro_left")]//p//text()').get()
        social_label=response.xpath('//div[contains(@class,"product-intro_right")]// span//text()').get()
        product_name=response.xpath('//div[contains(@class,"product-intro_afterBrand")]//h2//text()').get()
        product_url=response.url

        price=response.xpath('//div[contains(@class,"product-intro_priceWrapper")]//text()').getall()
        currency=price[0][0] if price else None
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

        breadcrumb=response.xpath('//li[contains(@class,"breadcrumb_listItem__")]//text()').getall()
        breadcrumb='>'.join(breadcrumb)

        promotions=response.xpath('//button[contains(@class,"promo-messaging_button")]//span//text()').getall()
        if len(promotions)!=0:
            promotion_description=promotions[0]
        else:
            promotion_description=None

        colour=response.xpath('//ul[contains(@class,"selector-group-array")]''//label[contains(@aria-label,"colour option")]/@aria-label').getall()
        if colour:    
            colour = [c.replace('colour option', '').strip() for c in colour]
            colour=','.join(colour)
        else:
            colour=response.xpath('//p[contains(@class,"selector-group_legend")]//span//text()').getall()[1]
        product_code= response.xpath('//p[contains(@class,"media-0_textXs__ZzHWu")]//text()').getall()[2]
    
        description_text=response.xpath('//div[contains(@class, "product-supporting-info_aboutThisStyle")]//p[contains(@class, "media-0_textSm__Q52Mz")]/text()').getall()
        if len(description_text)>1:
            description=description_text[1]
        else:
            description=None
        
        image_urls=response.xpath('//div[contains(@class,"zoomable-image_root")]//img//@srcset').getall()
        fit_and_style=response.xpath('//p[contains(text(), "Fit and style")]/following-sibling::div//p[contains(@class, "product-details_dimension")]/text()').getall()
        fit_and_style = ', '.join(fit_and_style)
        composition=response.xpath('//div[contains(@class, "product-details_compositionContainer")]//p[contains(@class, "media-0_textSm__Q52Mz")][2]/text()').get()
        care=response.xpath('//p[contains(@class,"product-details_careText")]//text()').getall()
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
	
