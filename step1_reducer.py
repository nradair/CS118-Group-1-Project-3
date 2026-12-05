import sys

word_counts = {} ######################### Are we actually supposed to use hashing

for line in sys.stdin:
    line = line.strip()

    # Parse input: word\tcount
    word, count = line.split('\t')

    # Aggregate counts
    if word in word_counts:
        word_counts[word] += int(count)
    else:
        word_counts[word] = int(count)

    # Sort by count (descending) and output
    sorted_words = dict(sorted(word_counts.item(), key=lambda x: x.items(1), reverse=True))

# Print result
for word, count in sorted_words:
    print(f"{word}\t{count}")