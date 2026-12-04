#GET: Read something.
#POST: post, gives to server.

#warmup.1
code = int(input("number: "))
def family(code):
    if 200 <= code < 300:
        return "success"
    if 300 <= code < 400:
        return "redirect"
    if 400 <= code < 500:
        return "client error"
    if 500 <=  code < 600:
        return "server error"
    return "unknown"

#warmup.2
import http.client

conn = http.client.HTTPSConnection("https://example.com/")
conn.request("GET", "/")
response = conn.getresponse()
print(response.status, response.reason)
conn.close()



