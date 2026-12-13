import os
import string
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
from nltk.stem import PorterStemmer, WordNetLemmatizer

os.chdir(os.path.dirname(os.path.abspath(__file__)))

for res in ["gutenberg", "punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4"]:
    nltk.download(res, quiet=True)

print("Тексти Project Gutenberg:")
print(gutenberg.fileids())

FILE_ID = "austen-sense.txt"
words = gutenberg.words(FILE_ID)

raw_text = gutenberg.raw(FILE_ID)
tokens = nltk.word_tokenize(raw_text)

total_words = len(words)
unique_words = len(set(words))
unique_words_lower = len(set(w.lower() for w in words))

print("\n=== Завдання 3 ===")
print("Кількість слів (токенів) у тексті:", total_words)
print("Кількість токенів через word_tokenize():", len(tokens))
print("Кількість унікальних слів:", unique_words)
print("Кількість унікальних слів (без урахування регістру):", unique_words_lower)
print(f"Унікальні слова становлять {unique_words / total_words * 100:.2f}% від усіх слів")
print(f"У середньому кожне слово повторюється {total_words / unique_words:.1f} раза")


def bar_chart(pairs, title, filename):
    """Будує стовпчасту діаграму для списку (слово, частота)."""
    labels = [w for w, _ in pairs]
    values = [c for _, c in pairs]
    plt.figure(figsize=(10, 5))
    plt.bar(labels, values, color="steelblue")
    plt.title(title)
    plt.xlabel("Слово")
    plt.ylabel("Частота")
    for i, v in enumerate(values):
        plt.text(i, v, str(v), ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    plt.savefig(filename, dpi=120)
    plt.show()

fdist = FreqDist(words)
top_ten = fdist.most_common(10)

print("\n=== Завдання 4 ===")
print("10 найбільш вживаних слів (до очищення):")
for w, c in top_ten:
    print(f"  {w!r}: {c}")

bar_chart(top_ten, "Топ-10 слів у austen-sense.txt (до очищення)", "top10_raw.png")

stop_words = set(stopwords.words("english"))

without_stop_words = [w for w in words if w.lower() not in stop_words]

table = str.maketrans("", "", string.punctuation)
stripped = [w.translate(table).lower() for w in without_stop_words]

clean_words = [w for w in stripped if w.isalpha() and w not in stop_words]

fdist_clean = FreqDist(clean_words)
top_ten_clean = fdist_clean.most_common(10)

print("\n=== Завдання 5 ===")
print("Слів після видалення стоп-слів і пунктуації:", len(clean_words))
print("10 найбільш вживаних слів після очищення:")
for w, c in top_ten_clean:
    print(f"  {w}: {c}")

bar_chart(top_ten_clean, "Топ-10 слів без стоп-слів і пунктуації", "top10_clean.png")

lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(w) for w in clean_words]
lemmas = [lemmatizer.lemmatize(w, pos="v") for w in lemmas]
top_ten_lemmas = FreqDist(lemmas).most_common(10)

stemmer = PorterStemmer()
stems = [stemmer.stem(w) for w in clean_words]
top_ten_stems = FreqDist(stems).most_common(10)

print("\n=== Завдання 6 ===")
print("10 найбільш вживаних слів після лематизації (WordNetLemmatizer):")
for w, c in top_ten_lemmas:
    print(f"  {w}: {c}")

print("\n10 найбільш вживаних слів після стемінгу (PorterStemmer):")
for w, c in top_ten_stems:
    print(f"  {w}: {c}")
