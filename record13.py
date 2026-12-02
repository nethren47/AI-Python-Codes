import os
import re
import pandas as pd

file_path = "experiment_13_study_materials.csv"

# Create a sample CSV if the file is not in the folder yet
if not os.path.exists(file_path):
    sample_data = pd.DataFrame({
        "Topic": ["Python Basics", "Object-Oriented Programming", "Data Structures"],
        "Concept": ["Loops", "Classes and Objects", "Lists and Dictionaries"],
        "Explanation": [
            "For loops repeat a block of code over items in a sequence.",
            "A class is a blueprint and an object is an instance created from that class.",
            "Lists store ordered items while dictionaries store key-value pairs.",
        ],
        "Keywords": [
            "for loop iteration sequence range",
            "class object self init method oop",
            "list dict key value indexing",
        ],
        "Quiz_Question": [
            "Which keyword starts a definite loop in Python?",
            "What is an instance of a class called?",
            "Which data structure stores key-value pairs?",
        ],
        "Difficulty": ["Easy", "Easy", "Easy"],
        "Answer": [
            "for",
            "An object",
            "Dictionary",
        ],
    })
    sample_data.to_csv(file_path, index=False)

df = pd.read_csv(file_path)


def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))


def retrieve_material(query):
    query_words = tokenize(query)
    scores = []
    for _, row in df.iterrows():
        searchable_text = " ".join([
            str(row["Topic"]),
            str(row["Concept"]),
            str(row["Explanation"]),
            str(row["Keywords"]),
        ])
        material_words = tokenize(searchable_text)
        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)
    best_index = scores.index(max(scores))
    if scores[best_index] == 0:
        return None, 0
    return df.iloc[best_index], scores[best_index]


def study_assistant(query):
    material, score = retrieve_material(query)
    if material is None:
        print("No matching material found. Try another concept.")
        return
    print("\n---- PERSONALIZED STUDY NOTES -----")
    print("Topic :", material["Topic"])
    print("Concept :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")
    print("\n---- QUICK QUIZ -----")
    print("Question :", material["Quiz_Question"])
    print("Difficulty :", material["Difficulty"])
    print("Answer :", material["Answer"])


study_assistant("explain class and object")