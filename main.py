import pandas as pd
from curl_cffi import requests
from lxml import html
from pathlib import Path


import config

class Discovery:

    def __init__(self):
        pass




    def run(self):
        pass

            



class PDP:

    def __init__(self):
        pass




    def discord_notify_webhook(self, webhook_url: str) -> bool:

        if not webhook_url:
            return False
        
        payload = {
            "content": (
                """
                @everyone
                **Page Scraped**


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
        



    
    def run(self, products):

        pass


if __name__ == "__main__":
    
    pass

