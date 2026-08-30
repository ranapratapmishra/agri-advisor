import pandas as pd

file_path = "Data/KCC_Call_Dataset.csv"

df = pd.read_csv(file_path)

print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nRows with Missing Answers:")
print(df[df["answers"].isnull()].head(10))

print("\nBlank Questions:")
print((df["questions"].astype(str).str.strip() == "").sum())

print("\nBlank Answers:")
print((df["answers"].astype(str).str.strip() == "").sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nSample Duplicate Rows:")
print(df[df.duplicated(keep=False)].head(10))

question_answer_counts = df.groupby("questions")["answers"].nunique()

multiple_answers = question_answer_counts[question_answer_counts > 1]

print("\nQuestions with Multiple Different Answers:")
print(len(multiple_answers))

multiple_question_list = multiple_answers.index.tolist()

print("\nExample Questions with Multiple Answers:")

for question in multiple_question_list[:5]:
    print("\nQUESTION:")
    print(question)

    print("\nANSWERS:")

    answers = df[df["questions"] == question]["answers"].dropna().unique()

    for i, answer in enumerate(answers, start=1):
        print(f"{i}. {answer}")

    print("-" * 60)