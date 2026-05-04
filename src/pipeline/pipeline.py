from src.data.loader import load_data
from src.preprocessing.combine import combine_text
from src.config.config import DATA_PATH, PROCESSED_PATH

from src.extraction.regex_extractor import RegexExtractor
from src.extraction.heuristic_extractor import HeuristicExtractor
from src.extraction.cleaner import ExtractionCleaner


def run_pipeline():
    df = load_data(DATA_PATH)

    # Step 1: Combine text
    df["combined_text"] = df.apply(combine_text, axis=1)

    # Step 2: Regex extraction
    df["regex_urls"] = df["combined_text"].apply(RegexExtractor.extract_urls)
    df["ips"] = df["combined_text"].apply(RegexExtractor.extract_ips)
    df["splunk"] = df["combined_text"].apply(RegexExtractor.extract_splunk)

    # Step 3: Heuristic extraction
    df["heuristic_candidates"] = df["combined_text"].apply(
        HeuristicExtractor.extract_candidates
    )

    # Step 4: Combine all candidates
    df["all_candidates"] = df.apply(
        lambda row: row["regex_urls"] + row["heuristic_candidates"],
        axis=1
    )

    # Step 5: Clean tokens
    df["cleaned_candidates"] = df["all_candidates"].apply(
        ExtractionCleaner.clean_tokens
    )

    # Step 6: Validate URLs
    df["final_urls"] = df["cleaned_candidates"].apply(
        ExtractionCleaner.validate_urls
    )

    # Save output
    df.to_excel(PROCESSED_PATH, index=False)

    print(f"Step 3 Completed: Cleaned output saved at {PROCESSED_PATH} ✅")

    return df