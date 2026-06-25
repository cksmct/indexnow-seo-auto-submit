import urllib.request
import json
import ssl

def submit_to_indexnow(host, key, url_list):
    """
    Submit URLs to search engines via the IndexNow protocol.
    """
    endpoint = "https://api.indexnow.org/indexnow"
    
    payload = {
        "host": host,
        "key": key,
        "keyLocation": f"https://{host}/{key}.txt",
        "urlList": url_list
    }
    
    data = json.dumps(payload).encode('utf-8')
    
    headers = {
        'Content-Type': 'application/json; charset=utf-8'
    }
    
    # Bypass local SSL verification for some environments
    context = ssl._create_unverified_context()
    
    req = urllib.request.Request(endpoint, data=data, headers=headers, method='POST')
    
    try:
        with urllib.request.urlopen(req, context=context) as response:
            if response.status in [200, 202]:
                print(f"✅ Successfully submitted {len(url_list)} URLs to IndexNow!")
            else:
                print(f"⚠️ Submitted, but returned status code: {response.status}")
    except Exception as e:
        print(f"❌ Failed to submit URLs: {e}")

if __name__ == "__main__":
    # Example Usage
    YOUR_DOMAIN = "your-website.com"
    YOUR_KEY = "your-verification-key"
    
    URLS_TO_INDEX = [
        f"https://{YOUR_DOMAIN}/",
        f"https://{YOUR_DOMAIN}/about",
        f"https://{YOUR_DOMAIN}/new-feature"
    ]
    
    submit_to_indexnow(YOUR_DOMAIN, YOUR_KEY, URLS_TO_INDEX)
