import sys
import re
import string
import os
from nltk.corpus import stopwords
from pathlib import Path
    
STOP_WORDS = set(stopwords.words('english'))

in_content = True
year = 0

def getTopWords(file_name):
    top_words = []
    with open(file_name, "r") as file:
        for line in file.readlines():
            word = line.split('\t')[0]
            top_words.append(word)
    return top_words

TOP_WORDS = getTopWords(Path(os.getenv("TOP_WORDS_FILE")))

for line in sys.stdin:
    line = line.rstrip()

    # Check for start or end of header
    if '======================================================================' in line:
        in_content = not in_content

    # Process content only
    if not in_content:
        if 'Year:' in line:
            year = int(line.split(':')[1].strip())
        continue

    # Extract words from lines
    words = re.findall(r'\b[\w\']+\b', line)

    # Clean word: remove punctuation, lowercase
    words = [word.lower().strip(string.punctuation) for word in words]

    for word in words:
        # Filter: minimum length 3, alphabetic only, not a stop word
        if len(word) >= 3 and word.isalpha() and word not in STOP_WORDS and word in TOP_WORDS:
            print(f"{word}\t{year}\t1")