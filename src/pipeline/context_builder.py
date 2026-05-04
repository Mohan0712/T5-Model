def build_context(text, signals):
    urls = ", ".join(signals["urls"]) if signals["urls"] else "unknown"
    ips = ", ".join(signals["ips"]) if signals["ips"] else "unknown"
    issues = ", ".join(signals["keywords"]) if signals["keywords"] else "unknown"

    return (
        "You are a senior SOC analyst.\n\n"

        "STRICT RULES:\n"
        "- Use ONLY given URLs and IPs\n"
        "- Do NOT invent new IPs or URLs\n"
        "- Keep output concise and professional\n\n"

        "OUTPUT FORMAT (STRICT):\n"
        "SUMMARY: <one clear sentence>\n"
        "ROOT CAUSE: <one sentence>\n"
        "IMPACT: <one sentence>\n"
        "SEVERITY: <Low/Medium/High/Critical>\n\n"

        f"Incident Text: {text}\n"
        f"URLs: {urls}\n"
        f"IPs: {ips}\n"
        f"Issues: {issues}\n\n"

        "Generate output now:"
    )