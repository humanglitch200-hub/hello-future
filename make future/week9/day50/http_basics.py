import http.client
def fetch_status(url):
    try: 
        #chopping and splitting
        rest = url.replace("https://", "").replace("http.//", "")
        host, _, path = rest.partition("/")
        if not host:
            return (None, "request failed")

        #filtering url
        if url.startswith("https://"):
            conn = http.client.HTTPSConnection(host)
        else:
            conn = http.client.HTTPConnection(host)

        conn.request("GET", path or "/")
        resp = conn.getresponse()
        status, reason = resp.status, resp.reason
        conn.close()
        return status, reason
    
    except http.client.HTTPException:
        return (None, "request failed")

#Request 1: method=GET, status=304, type= document
#Example Domain: <h1>

def check_site(url):
    status, reason = fetch_status(url)

    if status is None:
        print("could not reach.")
    if 200 == status:
            print("OK")
    elif 404 == status:        
            print("not found")
    elif 400 <= status <500:
            print(f"client error {status} ") 
    elif 500 <= status < 600:
            print(f"server error {status}")
    else:
        print(status)

def main():
    try:
        print("1. Check URLs")
        print("2. Quit")
        print()
        try:
             choice = int(input("choice: "))
        except ValueError:
             print("number!  (1-2)")
        if choice == 1:
            url = input("URL: ").strip().lower()
            if not url:
                 print("URL needed")
            check_site(url)

        elif choice == 2:
             print("...")

    except KeyboardInterrupt:
         print(".....")
        
if __name__ =="__main__":
     main()
     



