import pandas as pd
from curl_cffi import requests
from lxml import html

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


        print(f'{len(self._records)} son las urls encontradas\nListado: {self._records}')   
            



class PDP:

    def __init__(self):
        pass

    def run(self):
        pass



if __name__ == "__main__":
    Discovery().run()
