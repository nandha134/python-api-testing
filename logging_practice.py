import logging
logging.basicConfig(filename="api.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")
logging.debug("API request started")
logging.info("API request successful")
logging.warning("API response took longer than expected")
logging.error("API request failed")