import re

def extract_signals(text):
    text = str(text)

    url_pattern = r'([a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?)'
    ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

    urls = [u[0] for u in re.findall(url_pattern, text)]
    ips = re.findall(ip_pattern, text)

    keywords = []

    t = text.lower()
    if "latency" in t:
        keywords.append("latency")
    if "packet_loss" in t:
        keywords.append("packet_loss")
    if "timeout" in t:
        keywords.append("timeout")
    if "error" in t or "fail" in t:
        keywords.append("error")
    if "unauthorized" in t:
        keywords.append("security")

    return {
        "urls": list(set(urls)),
        "ips": list(set(ips)),
        "keywords": list(set(keywords))
    }