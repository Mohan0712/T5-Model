import re


class RegexExtractor:

    URL_PATTERNS = [
        r"https?://[^\s]+",
        r"\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}[^\s]*",
        r"\b[a-zA-Z0-9.-]+:\d{2,5}[^\s]*",
    ]

    IP_PATTERN = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

    # 🔥 STRICT SPLUNK PATTERN
    SPLUNK_PATTERN = r"(index=[a-zA-Z0-9_\-]+[^\n]*?(?:\|[^\n]+)*)"

    @staticmethod
    def extract_urls(text: str):
        results = []
        for pattern in RegexExtractor.URL_PATTERNS:
            results.extend(re.findall(pattern, text))
        return list(set(results))

    @staticmethod
    def extract_ips(text: str):
        return list(set(re.findall(RegexExtractor.IP_PATTERN, text)))

    @staticmethod
    def extract_splunk(text: str):
        if not text:
            return []

        results = []

        # 1. Strict regex (clean cases)
        pattern = r"(index=[a-zA-Z0-9_\-]+[^\n|]*(?:\|[^\n]+)*)"
        matches = re.findall(pattern, text)

        for m in matches:
            m = m.strip(".,()[]{}'\" ")
            if len(m) > 15:
                results.append(m)

        # 2. Heuristic fallback (important)
        words = text.split()

        for i, word in enumerate(words):
            if word.startswith("index="):
                candidate = word

            # try to extend context
                for j in range(i+1, min(i+6, len(words))):
                    if "|" in words[j] or "=" in words[j]:
                        candidate += " " + words[j]
                    else:
                        break

                if len(candidate) > 15:
                    results.append(candidate)

        return list(set(results))