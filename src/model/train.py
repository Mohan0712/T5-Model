import pandas as pd
from datasets import Dataset
from transformers import T5Tokenizer, T5ForConditionalGeneration, Trainer, TrainingArguments


MODEL_NAME = "t5-small"


def load_dataset(path):
    df = pd.read_csv(path)

    df = df.dropna()

    return Dataset.from_pandas(df)


def preprocess_function(examples, tokenizer):
    inputs = examples["input_text"]
    targets = examples["target_text"]

    model_inputs = tokenizer(
        inputs,
        max_length=512,
        truncation=True,
        padding="max_length"
    )

    labels = tokenizer(
        targets,
        max_length=128,
        truncation=True,
        padding="max_length"
    )

    model_inputs["labels"] = labels["input_ids"]

    return model_inputs


def train():

    dataset_path = "data/processed/t5_dataset.csv"

    dataset = load_dataset(dataset_path)

    tokenizer = T5Tokenizer.from_pretrained(MODEL_NAME)
    model = T5ForConditionalGeneration.from_pretrained(MODEL_NAME)

    tokenized_dataset = dataset.map(
        lambda x: preprocess_function(x, tokenizer),
        batched=True
    )

    # training_args = TrainingArguments(
    #     output_dir="models/t5_model",
    #     learning_rate=3e-4,
    #     per_device_train_batch_size=4,
    #     num_train_epochs=3,
    #     logging_dir="logs",
    #     save_strategy="epoch",
    #     evaluation_strategy="no",
    #     fp16=True
    # )


    training_args = TrainingArguments(
    output_dir="models/t5_model",
    learning_rate=3e-4,
    per_device_train_batch_size=8,
    num_train_epochs=3,
    logging_dir="logs",
    save_strategy="epoch",
    eval_strategy="no",
    fp16=True,                     # 🔥 REQUIRED
    dataloader_pin_memory=True,
    dataloader_num_workers=2,
)

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_dataset
    )

    trainer.train()

    model.save_pretrained("models/t5_model")
    tokenizer.save_pretrained("models/t5_model")

    print("✅ Model training complete and saved locally!")


if __name__ == "__main__":
    train()