import os
import pandas as pd

file_path = "experiment_11_prompting_techniques.csv"

# Create a sample CSV if the file is not in the folder yet
if not os.path.exists(file_path):
    sample_data = pd.DataFrame({
        "Role": ["Support Agent", "Support Agent", "Assistant"],
        "Task": ["Sentiment analysis", "Priority classification", "Rewrite request"],
        "Input_Text": [
            "The service was quick and helpful.",
            "The server is unavailable right now.",
            "can u send the project file",
        ],
        "Technique": ["Zero-Shot", "One-Shot", "Few-Shot"],
        "Example_Input": [
            "Great delivery and early arrival.",
            "Login page is slow today.",
            "send report",
        ],
        "Example_Output": [
            "Positive",
            "Low",
            "Please share the report when convenient.",
        ],
    })
    sample_data.to_csv(file_path, index=False)

df = pd.read_csv(file_path)

positive_words = {"quick", "perfectly", "excellent", "helpful", "love", "early", "great"}
negative_words = {"poor", "dull", "stopped", "broken", "slow", "unavailable"}


def sentiment_demo(sentence):
    words = set(str(sentence).lower().replace(".", "").replace(",", "").split())
    score = len(words & positive_words) - len(words & negative_words)
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"


def construct_prompt(row):
    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]

    if technique == "Zero-Shot":
        return f"You are a {role}. {task}: {text}"
    if technique == "One-Shot":
        return (
            f"You are a {role}. {task}. Example: "
            f"{row['Example_Input']} -> {row['Example_Output']}. New input: {text}"
        )
    if technique == "Few-Shot":
        return (
            f"You are a {role}. {task}. Examples: "
            f"{row['Example_Input']} -> {row['Example_Output']}."
        )
    return f"You are a {role}. {task}: {text}"


print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")
for _, row in df.iterrows():
    prompt = construct_prompt(row)
    if "sentiment" in str(row["Task"]).lower():
        response = sentiment_demo(row["Input_Text"])
    elif "priority" in str(row["Task"]).lower():
        response = "High" if "unavailable" in str(row["Input_Text"]).lower() else "Low"
    else:
        response = "Suggested rewrite: Please share the project file at your earliest convenience."

    print(f"\nPrompt: {prompt}")
    print(f"Response: {response}")