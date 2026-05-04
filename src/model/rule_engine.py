def classify_issue(keywords):
    keywords = [k.lower() for k in keywords]

    if any(k in keywords for k in ["latency", "delay", "timeout"]):
        return "Latency Issue"

    if any(k in keywords for k in ["error", "fail", "failure"]):
        return "System Error"

    if any(k in keywords for k in ["unauthorized", "attack", "brute"]):
        return "Security Incident"

    return "General Issue"


def get_severity(text, keywords):
    text = text.lower()

    if "critical" in text:
        return "Critical"
    if "high" in text:
        return "High"
    if "medium" in text:
        return "Medium"

    # heuristic
    if "packet_loss" in text or "timeout" in text:
        return "High"

    return "Low"