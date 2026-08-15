import re
import requests

def extract_links(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status() 
        
        html_content = response.text
        links = re.findall(r'href=["\'](https?://[^"\']+)["\']', html_content)
        unique_links = list(set(links))
        
        return unique_links

    except requests.exceptions.RequestException:
        return []

if __name__ == "__main__":
    target_url = "https://wikipedia.org"
    found_links = extract_links(target_url)
    
    for link in found_links[:10]:
        print(link)

