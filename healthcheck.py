import sys, urllib.request

try:
    urllib.request.urlopen("http://localhost:8080/health", timeout=5)
    sys.exit(0)
except Exception:
    sys.exit(1)
