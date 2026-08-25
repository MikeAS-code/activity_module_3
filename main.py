import pandas as pd
from curl_cffi import requests
from lxml import html
from pathlib import Path


import config

class Discovery:

    def __init__(self):
        self._records=set()


    def get_products_url(self, response_text):
        try:
            if response_text:
                tree=html.fromstring(response_text)

                products=tree.xpath('//div[contains(@class,"item-description")]/a/@href')

                for product in products:
                    self._records.add(product)

        except Exception as e:
            print('There was an error on get_products_url - Error: ',e)


    def run(self):

        flag=True
        page=1

        while flag:
            print(f'Looking for information from page {page}')
            
            params = {
                'results_only': 'true',
                'limit': '12',
                'theme': 'rio',
            }

            try:


                response = requests.get(f'{config.BASE_URL}/productos/page/{page}/', params=params, headers=config.HEADERS_DISCOVERY, timeout=config.TIMEOUT)

            
                if response and response.status_code == 200:

                    data=response.json()

                    if data['has_results']:

                        self.get_products_url(data.get('html',''))

                    else:

                        flag=False

                    flag=data.get('has_next',False)

                else:
                    print(f'Status code is different to 200 - Status code: {response.status_code}')
                    

            except Exception as e:
                print(f'The discovery requests has failed - Error: {e}')

            page+=1


        print(f'{len(self._records)} son las urls encontradas')   

        return list(self._records)

            



class PDP:

    def __init__(self):
        self._records=[]

    # Aqui deben de terminar de sacar los datos 
    # o crearse una nueva funcion para sacar los productos similares
    def get_field_product(self,tree,url_product):
        pass

        try:
            title=tree.xpath('.//h1[contains(@class,"js-product-name")]')[0].text
        except:
            title=''

        try:
            raw_price=tree.xpath('.//div[@class="js-price-display"]')[0].text
            price=float(raw_price.replace('.','').replace(',','.').replace('$','').strip())
        except:
            price=0

        try:
            description=tree.xpath('.//div[@id="product-description"]')[0].text_content()
        except:
            description=''

        try:
            raw_images=tree.xpath('.//a[contains(@class,"product-thumb")]/img/@srcset')
            images=[]
            for image in raw_images:
                images.append(f'https:{image}')
            image_main=images[0]

        except:
            images=[]
            image_main=''


        record={
            "url":url_product,
            "title":title,
            "price":price,
            "description":description,
            "image_main":image_main,
            "images":images,
        }

        self._records.append(record)



    def discord_notify_webhook(self, webhook_url: str) -> bool:

        if not webhook_url:
            return False
        
        payload = {
            "content": (
                """
                @everyone
                **Un Mate**


                """
            )
        }

        for data in self._records:
     
            msj=f'''
            -------------------------------------
                url:{data['url']}
                title:{data['title']}
                price: {data['price']}

            -------------------------------------

            '''

            payload['content']+=msj

        try:
            resp = requests.post(webhook_url, json=payload)
            if resp.status_code == 200 or resp.status_code == 204:
                print('Message send to Discord channel')
            else:
                raise Exception(f'There was an error in discord_notify_webhook -  Status code: {resp.status_code}')
        except Exception as e:
            print(f'There was an error in discord_notify_webhook -  Error: {e}')
        


    def parser_html_product(self, response_text, url_product):
        try:
            tree=html.fromstring(response_text)
            self.get_field_product(tree,url_product)

        except Exception as e:
            print(f"There was an error on parser_html_product - Error:{e}")


    def get_html_product(self, url_product):
        try:
            response=requests.get(url_product, headers=config.HEADERS_PDP, timeout=config.TIMEOUT, impersonate='chrome')
            if response and response.status_code==200:
                self.parser_html_product(response.text, url_product)
            else:
                print(f'The product requests has failed - Status code: {response.status_code}')
        except Exception as e:
            print(f'There was an error on get_html_product - Error: {e}')


    # Modifique la funcion para que tenga una manera correcta de guardar los datos
    def save_information(self):
        try:
            df = pd.DataFrame(self._records)

            output_dir = Path("output")
            output_dir.mkdir(parents=True, exist_ok=True)

            output_file = output_dir / "products.csv"

            df.to_csv(output_file, encoding="utf-8", index=False)
        except Exception as e:
            print(f'There was an error on save_information - Error:{e}')
    
    def run(self, products):

        for index, product in enumerate(products[0:5],start=1):
            print(f'Product #{index}/{len(products)}')
            self.get_html_product(product)

        self.save_information()

        self.discord_notify_webhook(config.WEBHOOKS)


if __name__ == "__main__":

    print('Start crawler')

    products=Discovery().run()

    PDP().run(products)


    print('End crawler')

