import sys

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
    sorted_words = dict(sorted(word_counts.item(), key=lambda x: x.items(1).items(0), reverse=False))

# Print result
for word, count in sorted_words:
    print(f"{word}\t{count}")