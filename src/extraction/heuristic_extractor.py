class HeuristicExtractor:

    @staticmethod
    def extract_candidates(text: str):
        if not text:
            return []

        tokens = text.split()
        candidates = []

        for token in tokens:

            token = token.strip(".,()[]{}'\"")

            # Only consider tokens that look like endpoints
            if (
                '.' in token or
                '/' in token or
                ':' in token
            ):
                # Avoid obvious labels
                if token.lower() in ["description", "comments", "notes"]:
                    continue

                candidates.append(token)

        return list(set(candidates))