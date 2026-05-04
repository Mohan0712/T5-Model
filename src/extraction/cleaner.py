import re


class ExtractionCleaner:

    NOISE_WORDS = {
        "state", "priority", "comments", "notes",
        "engineer", "summary", "account", "number",
        "description", "work", "additional"
    }

    TIME_PATTERN = re.compile(r"\d{2}:\d{2}:\d{2}")

    @staticmethod
    def clean_tokens(tokens):
        cleaned = []

        for t in tokens:
            t = t.strip(".,()[]{}'\"")

            # Remove empty
            if not t or len(t) < 4:
                continue

            # Remove time stamps
            if ExtractionCleaner.TIME_PATTERN.fullmatch(t):
                continue

            # Remove pure numbers
            if t.isdigit():
                continue

            # Remove noise words
            if t.lower() in ExtractionCleaner.NOISE_WORDS:
                continue

            cleaned.append(t)

        return list(set(cleaned))

    @staticmethod
    def validate_urls(tokens):
        valid = []

        for t in tokens:
            t_lower = t.lower()

            # Must look like endpoint
            if not ('.' in t or ':' in t or '/' in t):
                continue

            # Reject labels (very important)
            if t_lower.endswith(':'):
                continue

            if any(t_lower.startswith(x) for x in [
                "description", "comments", "notes",
                "engineer", "account", "priority", "state", "number"
            ]):
                continue

            # Reject key:value patterns like number:CS123
            if ":" in t and not any(char.isdigit() for char in t):
                continue

            # Reject pure words
            if t.isalpha():
                continue

            valid.append(t)

        return list(set(valid))