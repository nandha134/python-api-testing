import requests
import logging
url = "https://dummyjson.com/users"
logging.basicConfig(filename="api.log",level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")
try:
    response = requests.get(url,timeout=0.01)
    print(response.status_code)
    response.raise_for_status()

except requests.exceptions.Timeout:
    logging.exception("API request Timed out")
except requests.exceptions.ConnectionError:
    logging.exception("API returned connection error")   
except requests.exceptions.HTTPError:
    logging.exception("API request http error")
