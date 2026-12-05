# example.com Server header: Google Fronten

import http.client
import urllib.parse

def content_type(url):
    parsed = urllib.parse.urlparse(url)
    conn = http.client.HTTPSConnection(parsed.hostname, timeout=10)
    try:
        conn.request("GET", parsed.path or "/")
        response = conn.getresponse()
        return response.getheader("Content-Type")
    finally:
        conn.close()

def all_headers(url):
    parsed = urllib.parse.urlparse(url)
    conn = http.client.HTTPSConnection(parsed.hostname, timeout=10)
    try:
        conn.request("GET", parsed.path or "/")
        responce = conn.getresponse()
        return responce.getheaders()
    finally:
        conn.close()

print(all_headers("https://example.com/"))

