import scrapy

class tempspider(scrapy.Spider):
    name = 'tempspider'
    start_urls =['https://www.empik.com/ksiazki/podreczniki-szkolne-edukacja/liceum-i-technikum,314704,s']
    

    def parse(self, response):
        base_url = 'https://www.empik.com'
        for products in response.css('div.search-list-item-hover'):
      
            yield {
                'name' : products.css('strong.ta-product-title::text').get(),
                'price' : products.css('div.price.ta-price-tile::attr(content)').get(),
                'href' : (base_url + products.css('a.img.seoImage::attr(href)').get()),
                'author' : products.css('a.smartAuthor::attr(title)').get()
            }
        
           
        next_page = response.css('a.arrow.next.ta-next-page::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)