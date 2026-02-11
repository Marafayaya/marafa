import requests

def get_cat_fact():
    """
    returns:
        dict: {
           "fact": str,
           "length": int,
           "source": str,
           "success": bool
           }
    """
    url = "https://catfact.ninja/fact"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()

        if "fact" not in data or "length" not in data:
            return {
                "success": False,
                "error": "Invalid API response structure"
            }
        
        return {
            "fact": data["fact"],
           "length": data["length"],
           "source": "catfact.ninja",
           "success": True
        }
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out"
        }
    except requests.exceptions.ConnectionError:
        return {
            "success": False,
            "error": "Network connection error"
        }
    except requests.exceptions.HTTPError as e:
        return {
            "success": False,
            "error": f"HTTP error: {str(e)}"
        }
    except  ValueError:
        return {
            "success": False,
            "error": "Invalid JSON response"
        }
    except  Exception as r:
        return {
            "success": False,
            "error": f"Unexpected error: {str(e)}"
        }
        