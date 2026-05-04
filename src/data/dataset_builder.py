import pandas as pd
import ast
import random
from src.config.config import PROCESSED_PATH


# -------------------------------
# 🔹 Convert string → list safely
# -------------------------------
def safe_convert_to_list(value):
    if isinstance(value, list):
        return value

    if isinstance(value, str):
        try:
            return ast.literal_eval(value)
        except:
            return []

    return []


# -------------------------------
# 🔹 Inject noise into text
# -------------------------------
def inject_noise(text):
    noise_patterns = [
        "####", "???", "!!!",
        "[ERROR]", "[WARN]",
        "random_log_123",
        "timestamp:12:45:22",
        "user:admin",
        "###DEBUG###"
    ]

    words = text.split()

    for _ in range(random.randint(1, 3)):
        idx = random.randint(0, len(words))
        words.insert(idx, random.choice(noise_patterns))

    return " ".join(words)


# -------------------------------
# 🔹 Dynamic summary generator
# -------------------------------
def generate_summary(urls, ips, splunk, text):

    text_lower = str(text).lower()

    # Variation in phrasing
    latency_phrases = [
        "High latency was observed",
        "Latency issue detected",
        "Significant delay noticed"
    ]

    error_phrases = [
        "An error was detected",
        "System error encountered",
        "Failure observed"
    ]

    general_phrases = [
        "A system issue was observed",
        "Unexpected behavior detected",
        "Potential issue identified"
    ]

    # Detect issue type dynamically
    if "latency" in text_lower:
        issue = random.choice(latency_phrases)
    elif "error" in text_lower or "fail" in text_lower:
        issue = random.choice(error_phrases)
    else:
        issue = random.choice(general_phrases)

    # Handle missing values safely
    url = urls[0] if urls else "unknown resource"
    ip = ips[0] if ips else "unknown source"

    return f"{issue} in {url} originating from IP {ip}."


# -------------------------------
# 🔹 Build training dataset
# -------------------------------
def build_training_dataset(output_path="data/processed/t5_dataset.csv"):

    df = pd.read_excel(PROCESSED_PATH)

    input_texts = []
    target_texts = []

    for _, row in df.iterrows():

        combined_text = str(row.get("combined_text", ""))

        urls = safe_convert_to_list(row.get("final_urls", []))
        ips = safe_convert_to_list(row.get("ips", []))
        splunk = safe_convert_to_list(row.get("splunk", []))

        urls_str = ", ".join(urls)
        ips_str = ", ".join(ips)
        splunk_str = ", ".join(splunk)

        # 🔥 Add noise
        noisy_text = inject_noise(combined_text)

        # 🔥 Updated prompt (more intelligent)
        input_text = (
            "generate a detailed technical incident summary: "
            f"TEXT: {noisy_text} "
            f"URLS: {urls_str} "
            f"IPS: {ips_str} "
            f"SPLUNK: {splunk_str}"
        )

        # 🔥 Dynamic summary
        summary = generate_summary(urls, ips, splunk, combined_text)

        input_texts.append(input_text)
        target_texts.append(summary)

    dataset = pd.DataFrame({
        "input_text": input_texts,
        "target_text": target_texts
    })

    dataset.to_csv(output_path, index=False)

    print(f"✅ T5 dataset created with noise at {output_path}")