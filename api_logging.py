import requests
import logging
logging.basicConfig(filename="api.log",level=logging.INFO,format="%(asctime)s- %(levelname)s-%(message)s")
url = "https://httpbin.org/status/500"
try: 
    logging.info(f"sending request to{url},method=get")
    response = requests.get(url,timeout=5)
   
    logging.info(f"response code:,{response.status_code},response time:,{response.elapsed.total_seconds()}")
    response.raise_for_status()

except requests.exceptions.RequestException as error:
    logging.exception(f"The Error is:{error}")

else:
    print("retrieved response successfully")
    logging.info("retrievd response")

finally:
    print("process complete")
    logging.info("process complete")
