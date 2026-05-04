def clean_output(text, signals=None):
    import re

    text = str(text)

    if signals:
        allowed_urls = set(signals.get("urls", []))
        found_urls = re.findall(r"[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}[^\s]*", text)

        for url in found_urls:
            if url not in allowed_urls:
                text = text.replace(url, "")

    if signals:
        allowed_ips = set(signals.get("ips", []))
        found_ips = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text)

        for ip in found_ips:
            if ip not in allowed_ips:
                text = text.replace(ip, "")

    # Remove junk
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^\x00-\x7F]+", "", text)
    text = re.sub(r"\s+", " ", text)

    # Remove accidental booleans
    text = text.replace("True", "").replace("False", "")

    # ✅ ONLY these sections now
    sections = ["SUMMARY:", "ROOT CAUSE:", "IMPACT:", "SEVERITY:"]
    for sec in sections:
        text = text.replace(sec, f"\n{sec}")

    return text.strip()