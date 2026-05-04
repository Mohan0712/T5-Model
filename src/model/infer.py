import sys
from pathlib import Path

import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.extraction.signal_extractor import extract_signals
from src.pipeline.context_builder import build_context
from src.pipeline.post_processor import clean_output
from src.model.template_engine import generate_summary

# ---------------------------
# CONFIG
# ---------------------------
MODEL_PATH = "models/t5_incident_model"
USE_MODEL = False   # 🔥 IMPORTANT → Set True if you want model enhancement


# ---------------------------
# LOAD MODEL (only if needed)
# ---------------------------
if USE_MODEL:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")

    tokenizer = T5Tokenizer.from_pretrained(MODEL_PATH)
    model = T5ForConditionalGeneration.from_pretrained(MODEL_PATH).to(device)


# ---------------------------
# MODEL GENERATION FUNCTION
# ---------------------------
def generate_with_model(text, signals):
    context = build_context(text, signals)

    inputs = tokenizer(
        context,
        return_tensors="pt",
        truncation=True,
        padding=True
    ).to(model.device)

    outputs = model.generate(
        **inputs,
        max_length=150,
        num_beams=4,
        repetition_penalty=1.5,
        no_repeat_ngram_size=3,
        early_stopping=True
    )

    summary = tokenizer.decode(outputs[0], skip_special_tokens=True)
    summary = clean_output(summary, signals)

    return summary


# ---------------------------
# MAIN INFERENCE
# ---------------------------
def run_inference(text):
    signals = extract_signals(text)

    # ✅ RULE-BASED OUTPUT (PRIMARY)
    result = generate_summary(signals, text)

    # 🔁 OPTIONAL MODEL ENHANCEMENT
    if USE_MODEL:
        model_summary = generate_with_model(text, signals)
        result["SUMMARY"] = model_summary

    # PRINT OUTPUT
    print("\n🔹 GENERATED SUMMARY:\n")
    for k, v in result.items():
        print(f"{k}: {v}")


# ---------------------------
# TEST INPUT
# ---------------------------
if __name__ == "__main__":
    test_input = """
    ALERT: High error rate detected
    service.company.net/v1/resource failing intermittently
    IPs involved: 192.168.200.12, 172.16.0.101
    Additional Comments: latency spike, timeout issues, packet_loss detected
    """

    run_inference(test_input)