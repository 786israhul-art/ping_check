import requests
import time

def ping_url(url):

    start = time.time()

    try:
        response = requests.get(url, timeout=5)

        response_time = (time.time() - start) * 1000

        return {
            "status_code": response.status_code,
            "response_time": response_time
        }

    except Exception:

        return {
            "status_code": 0,
            "response_time": 0
        }