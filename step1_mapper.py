import sys
import re
import string
from nltk.corpus import stopwords
    
STOP_WORDS = set(stopwords.words('english'))

Header_Footer = True

for line in sys.stdin:
    line = line.rstrip()

    # Check for start of content marker
    if '*** START OF' in line:
        Header_Footer = False

    # Check for end of content marker
    if '*** END OF' in line:
        Header_Footer = True

    if Header_Footer:
        pass

    # Check for Table of Content
    # Want to stetp in_content here, possibly also replace Header_Footer with in_content

    # Process content only
    in_content = True
    if in_content:
        pass

    # Extract words from lines
    words = re.findall(r'\b[\w\']+\b', line)

    # Clean word: remove punctuation, lowercase
    words = [word.lower().strip(string.punctuation) for word in words]

    for word in words:
        # Filter: minimum length 3, alphabetic only, not a stop word
        if len(word) >= 3 and word.isalpha() and word not in STOP_WORDS:
            print(f"{word}\t1")