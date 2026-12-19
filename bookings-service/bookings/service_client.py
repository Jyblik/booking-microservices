import httpx

SERVICE_SERVICE_URL="http://servs-web:8000"
USER_SERVICE_URL="http://users-web:8000"

def get_service_details(service_id):
    try:
        with httpx.Client(timeout=10) as client:
            responce = client.get(f"{SERVICE_SERVICE_URL}/api/services/{service_id}/aval/")
            if responce.status_code != 200:
                print("BODY:", responce.text, flush=True)
            responce.raise_for_status()
            return responce.json()
        
    except httpx.TimeoutException:
        raise Exception("timeout")
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            raise Exception("404")
        raise Exception("Error", exc.response.status_code)
    
def get_user_email(user_id):
    try:
        responce = httpx.get(f"{USER_SERVICE_URL}/api/retrieveuser/{user_id}/")
        responce.raise_for_status()
        return responce.json()
    except httpx.TimeoutException:
        raise
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            raise Exception("404")
        raise Exception("Error", exc.response.status_code)