import http.client
import urllib.parse

# Request header 1: sec-ch-ua-platform = "Linux"
# Request header 2: sec-ch-ua-mobile = ?0

def fetch_headers(url):
    parsed = urllib.parse.urlparse(url)
    if not parsed.hostname:
        return {}
    conn = http.client.HTTPSConnection(parsed.hostname, timeout=10)
    try:
        conn.request("GET", parsed.path or "/")
        response = conn.getresponse()
        return dict(response.getheaders())

    except (http.client.HTTPException, OSError):
        return {}
    finally:
        conn.close()


def show_key_headers(url):
    headers = fetch_headers(url)
    if not headers:
        print("could not reach")
        return

    print(f"Content-Type:   {headers.get('Content-Type', 'missing')}")
    print(f"Content-Length: {headers.get('Content-Length', 'missing')}")
    print(f"Server:         {headers.get('Server', 'missing')}")


def three_urls():
    for url in ("https://example.com/", "https://httpbin.org/headers", "https://httpbin.org/status/500"):
        print(f"\n=== {url} ===")
        show_key_headers(url)

def main():
    try:
        print("1. Show key headers")
        print("2. Test 3 urls")
        print("3. Quit")
        try:
            choice = int(input("choice: "))
        except ValueError:
            print("invalid choice (1-2)!")
            return

        if choice == 1:
            # URLs to use(have checked before):
            # https://example.com/
            # https://httpbin.org/headers
            # https://httpbin.org/status/500
            url = input("url: ").strip()
            if not url:
                print("wanted url")
                return 
            show_key_headers(url)

        elif choice == 2:
            three_urls()

        elif choice == 3:
            print("bye")
        else:
            print("enter valid choice")

    except KeyboardInterrupt:
        print("-.........")

if __name__ == "__main__":
    main()


