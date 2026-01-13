from reading_text_file import reading_text_file
from processing import clean_text
from analysis import extract_keywords

text = reading_text_file("sample-text.txt")
cleaned_text = clean_text(text)

top_n = int(input("how many want you keywords should be extracted? : "))

keywords = extract_keywords(cleaned_text, top_n)

print("\nTop Keywords: ")

for word, score in keywords:
    print(f"{word} ({score: .2f})")
