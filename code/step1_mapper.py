import sys
import re
import string
from nltk.corpus import stopwords
    
STOP_WORDS = set(stopwords.words('english'))

in_content = True

for line in sys.stdin:
    line = line.rstrip()

    # Check for start or end of header
    if '======================================================================' in line:
        in_content = not in_content

    # Process content only
    if not in_content:
        continue

    # Extract words from lines
    words = re.findall(r'\b[\w\']+\b', line)

    # Clean word: remove punctuation, lowercase
    words = [word.lower().strip(string.punctuation) for word in words]

    for word in words:
        # Filter: minimum length 3, alphabetic only, not a stop word
        if len(word) >= 3 and word.isalpha() and word not in STOP_WORDS:
            print(f"{word}\t1")