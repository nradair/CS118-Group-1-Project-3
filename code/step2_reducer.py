import sys
import os
from pathlib import Path

def getTopWordsDict(file_name):
    top_words = {}
    with open(file_name, "r") as file:
        for line in file.readlines():
            vals = line.split('\t')
            top_words[vals[0].strip()] = vals[1].strip()
    return top_words

TOP_WORDS = getTopWordsDict(Path(os.getenv("TOP_WORDS_FILE")))

word_counts = {}

for line in sys.stdin:
    line = line.strip()

    # Parse input: word\tcount
    word, year, count = line.split('\t')

    # Aggregate counts
    if word in word_counts:
        if year in word_counts[word]:
            word_counts[word][year] += int(count)
        else:
            word_counts[word][year] = int(count)
    else:
        word_counts[word] = {}
        word_counts[word][year] = int(count)

# Sort by count (descending) and output
sorted_words = sorted(word_counts.items(), key=lambda x: list(x[1].values())[0], reverse=False)

# Print result
for word, years in sorted_words:
    print(f"Word: {word} (Total: {TOP_WORDS[word]})")
    for year, count in years.items():
        print(f"\t{year}:\t{count}")