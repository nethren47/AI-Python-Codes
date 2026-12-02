import os
import pandas as pd


def evaluate_prompt(prompt):
    text = str(prompt).lower()
    features = {
        "Role": any(word in text for word in ["act as", "you are"]),
        "Context": any(
            word in text
            for word in ["student", "manager", "college", "project", "report"]
        ),
        "Clear task": any(
            word in text
            for word in ["explain", "draft", "review", "summarize", "compare"]
        ),
        "Constraints": any(
            word in text
            for word in ["words", "bullet", "under", "three", "five"]
        ),
        "Output format": any(
            word in text
            for word in ["table", "subject", "bullet", "points", "example"]
        ),
    }
    return sum(features.values()), features


file_path = "experiment_10_prompt_evaluation.csv"

# Create a sample CSV if the file is not in the folder yet
if not os.path.exists(file_path):
    sample_data = pd.DataFrame({
        "Prompt_ID": [1, 2, 3],
        "Task": ["Email Draft", "Concept Explanation", "Project Summary"],
        "Weak_Prompt": [
            "write an email",
            "tell me about loops",
            "summarize my project",
        ],
        "Improved_Prompt": [
            "Act as a college student project manager and draft a short email under 100 words with a clear subject line.",
            "You are a CS tutor; explain Python for loops for a college student using three bullet points and an example.",
            "Act as a team lead and summarize the college project report in a comparison table under 150 words.",
        ],
    })
    sample_data.to_csv(file_path, index=False)

df = pd.read_csv(file_path)

print("------ PROMPT DESIGN AND EVALUATION ------")
for _, row in df.iterrows():
    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])
    improved_score, features = evaluate_prompt(row["Improved_Prompt"])
    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
    print(f"Weak prompt score : {weak_score}/5")
    print(f"Improved prompt score : {improved_score}/5")
    print("Satisfied features :", ", ".join(k for k, v in features.items() if v))
    print(
        "Evaluation :",
        "Improved" if improved_score > weak_score else "Needs review",
    )

df["Weak_Score"] = df["Weak_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
df["Improved_Score"] = df["Improved_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

print("\n---- OVERALL SUMMARY ----")
print("Average weak prompt score :", round(df["Weak_Score"].mean(), 2))
print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))
print(
    "\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM evaluation."
)