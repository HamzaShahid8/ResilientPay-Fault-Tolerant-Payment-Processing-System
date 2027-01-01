import requests
import time

GATEWAY_URL = 'http://127.0.0.1:8001/gateway/process-payment/'


def call_payment_gateway(amount, scenario):
    
    # max retry attempts
    max_retries = 3
    
    # retry mechanism
    for attempt in range(1, max_retries + 1):

        try:
            print(f"Attempt: {attempt}")

            response = requests.post(
                GATEWAY_URL,
                json={
                    "amount": str(amount),
                    "scenario": scenario
                },
                timeout=5
            )

            # Retry only on temporary server error
            if response.status_code == 503:

                if attempt == max_retries:
                    return response
                
                # exponential backoff
                wait_time = 2 ** attempt

                print(
                    f"Gateway unavailable. "
                    f"Retrying after {wait_time} seconds..."
                )

                time.sleep(wait_time)
                continue

            return response

        except requests.exceptions.Timeout:

            print("Request timeout.")

            if attempt == max_retries:
                raise

            wait_time = 2 ** attempt

            print(f"Retrying after {wait_time} seconds...")
            time.sleep(wait_time)

        except requests.exceptions.ConnectionError:

            print("Connection failed.")

            if attempt == max_retries:
                raise

            wait_time = 2 ** attempt

            print(f"Retrying after {wait_time} seconds...")
            time.sleep(wait_time)