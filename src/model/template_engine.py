def generate_summary(signals, text):
    urls = signals.get("urls", [])
    ips = signals.get("ips", [])
    keywords = signals.get("keywords", [])

    from src.model.rule_engine import classify_issue, get_severity

    issue = classify_issue(keywords)
    severity = get_severity(text, keywords)

    url_part = urls[0] if urls else "unknown resource"
    ip_part = ips[0] if ips else "unknown source"

    # SUMMARY
    summary = f"{issue} detected in {url_part} originating from IP {ip_part}."

    # ROOT CAUSE
    if issue == "Latency Issue":
        root = "Likely due to network congestion or backend performance degradation."
    elif issue == "System Error":
        root = "Likely due to application failure or service instability."
    elif issue == "Security Incident":
        root = "Potential malicious activity or unauthorized access attempt."
    else:
        root = "Cause requires further investigation."

    # IMPACT
    impact = "May affect service availability and user experience."

    return {
        "SUMMARY": summary,
        "ROOT CAUSE": root,
        "IMPACT": impact,
        "SEVERITY": severity
    }