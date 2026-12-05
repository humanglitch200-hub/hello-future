import http.client
import urllib.parse

# Request header 1: sec-ch-ua-platform = "Linux"
# Request header 2: sec-ch-ua-mobile = ?0

def fatch_headers(url):
    parsed = urllib.parse.urlparse(url)
    conn = http.client.HTTPSConnection(parsed.hostname, timeout=10)
    try:
        conn.request("GET", parsed.path or "/")
        responce = conn.getresponse()
        return dict(responce.getheaders())

    except http.client.HTTPSConnection:
        return {}
    finally:
        conn.close()

def show_key_headers(url):
    headers = fatch_headers(url)
    if not headers:
        print("could not reach")
        return

    print(f"Content-Type:   {headers.get('Content-Type', 'missing')}")
    print(f"Content-Length: {headers.get('Content-Length', 'missing')}")
    print(f"Server:         {headers.get('Server', 'missing')}")

def main():
    try:
        print("1. Show key headers")
        print("2. Quit")
        try:
            choice = int(input("choice: "))
        except ValueError:
            print("invalid choice (1-2)!")

        if choice == 1:
            url = input("url: ").strip()
            if not url:
                print("wanted url")
            show_key_headers(url)

        if choice == 2:
            print("......")

    except KeyboardInterrupt:
        print("-.........")

if __name__ == "__main__":
    main()


