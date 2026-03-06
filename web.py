import requests
from bs4 import BeautifulSoup
import webbrowser
import re
import nltk
from nltk.tokenize import word_tokenize
from stem import Signal
from stem.control import Controller
import socket
import sock
import urllib.parse
from urllib.parse import urlparse
import os



# Function to renew Tor circuit (get new IP)
with Controller.from_port(port=9051) as controller:
    controller.authenticate()
    controller.signal(Signal.NEWNYM)

# Configure Tor proxy
proxies = {
    "http": "socks5h://localhost:9150",
    "https": "socks5h://localhost:9150"
}


def search_engine(argument):
	match argument:
		case '1':
			return "http://torchdeedp3i2jigzjdmfpn5ttjhthh5wbmda2rr3jvqjg5p77c54dqd.onion/"
		case '2':
			return "https://www.bing.com/"
			
		case default:
			return None

def fetch_web_page(query,head):
    url = f"{head}/search?q={query.replace(' ', '+')}"
   # webbrowser.open(url)
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3",
    "Accept-Language": "en-US,en;q=0.9"}

    response = requests.get(url,proxies=proxies,headers=headers)
    if response.status_code == 200:
        return response.text
    else:
        print("Failed to fetch the web page.")
        return None

def link_search(web_content):
        soup = BeautifulSoup(web_content,"html.parser")
        links = soup.find_all('a')
        parsed_href = None 
        for link in links:
            href = link.get('href')
            if href and not href.startswith('/') and 'onion' in href:
               parsed_href = urllib.parse.urljoin( search_engine(x), href)
               links_type = check_link_type(parsed_href) 
               
               print(f'{parsed_href}: {links_type}')  

        
def get_file_extension(url):
    _, file_extension = os.path.splitext(url)
    return file_extension.lower()

def check_link_type(url):
    try:
        response = requests.head(url,proxies=proxies)
        content_type = response.headers.get('content-type')
        
        if content_type.startswith('text/html'):
            
            return 'webside'
        elif content_type.startswith('application'):
            file_extension = get_file_extension(url)
            return f'File: {file_extension}'
        else:
            return 'Unknown'
    except requests.ConnectionError:
        return 'Connection Error'
    except Exception as e:
        return f'Error: {str(e)}'
    
    


if __name__ == "__main__":

    x = input('search engines \n 1.torch \n 2.google \n chose the any one search engines -')
    search_input = input("Enter your search query: ")
    head = search_engine(x)
    web_content=fetch_web_page(search_input,head)
    link_search(web_content)
    
   
   
