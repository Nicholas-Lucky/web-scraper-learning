from urllib.request import urlopen, Request
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from gzip import decompress
import requests
import zipfile
import io
from time import sleep

def main():
    url = "https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
        "Host": "www.sec.gov"
    }

    request = Request(url, headers=headers)
    page = urlopen(request)

    # In headers we set "Accept-Encoding" to gzip, so we need to decompress the gzip that we get back I think
    html = decompress(page.read())
    
    soup = BeautifulSoup(html, "html.parser")

    text = soup.get_text()
    # print(text)
    
    # Source: https://stackoverflow.com/questions/70120185/using-beautiful-soup-to-log-in-web-page-and-download-multiple-zip-files
    # I guess the idea is that zip files are presented as links, which makes sense
    for link in soup.find_all("a"):
        # print(link["href"])
        # print(link["href"][-4:])

        if link["href"][-4:] == ".zip":
            # print(link["href"][-4:])
            # print(link["href"])
            # print("got here, before downloading a zip file")

            download_url = urljoin(url, link["href"])
            zip_file_response = requests.get(url=download_url, headers=headers)
            content = zip_file_response.content

            # print("got here, after maybe downloading a zip file")

            with zipfile.ZipFile(io.BytesIO(content)) as zf:
                zf.extractall("automated_extracted_test_data")

            # print("got here, after extracting the zip file into another folder")

            # TODO: Find a suitable amount of time to sleep given the request limit
            sleep(1)

            # This is to just download one zip file for now for testing
            break

main()
