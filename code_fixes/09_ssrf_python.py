import requests
import socket
import ipaddress
from urllib.parse import urlparse

ALLOWED_HOSTS = {"example.com", "api.example.com"}

def is_safe_url(url):
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return False

    host = parsed.hostname
    if not host:
        return False

    if host not in ALLOWED_HOSTS:
        return False

    try:
        ip = ipaddress.ip_address(socket.gethostbyname(host))

        if ip.is_private or ip.is_loopback or ip.is_link_local:
            return False
    except Exception:
        return False

    return True

url = input("Enter URL: ").strip()

if not is_safe_url(url):
    print("Blocked unsafe URL")
else:
    try:
        response = requests.get(url, timeout=5, allow_redirects=False)
        print(response.text)
    except requests.RequestException:
        print("Request failed")