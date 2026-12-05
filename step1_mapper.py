import sys
import re
import string
from nltk.corpus import stopwords
    
STOP_WORDS = set(stopwords.words('english'))

KNOWN_DATES = {
    # Arthur Conan Doyle - Sherlock Holmes
    'study in scarlet': 1887,
    'sign of the four': 1890,
    'adventures of sherlock holmes': 1892,
    'memoirs of sherlock holmes': 1894,
    'hound of the baskervilles': 1902,
    'return of sherlock holmes': 1905,
    'valley of fear': 1915,
    'his last bow': 1917,
    'bruce-partington plans': 1908,
    
    # Edgar Allan Poe
    'edgar allan poe': 1845,
    'works of edgar allan poe': 1845,
    
    # Agatha Christie
    'mysterious affair at styles': 1920,
    'murder on the links': 1923,
    'poirot investigates': 1924,
    'secret adversary': 1922,
    'man in the brown suit': 1924,
    
    # G. K. Chesterton - Father Brown
    'innocence of father brown': 1911,
    'wisdom of father brown': 1914,
    
    # Wilkie Collins
    'moonstone': 1868,
    
    # Gaston Leroux
    'mystery of the yellow room': 1907,
    'secret of the night': 1914,
    
    # A. A. Milne
    'red house mystery': 1922,

    # Dorothy L. Sayers
    'whose body': 1923,
    
    # Arthur J. Rees
    'hand in the dark': 1920,
}

for line in sys.stdin:
    line = line.rstrip()

    # Check for start of content marker
    if '*** START OF' in line:
        pass

    # Check for end of content marker
    if '*** END OF' in line:
        pass

    # Check for Table of Content

    # Process content only
    if in_content:
        pass

    # Extract words from lines
    words = re.findall(r'\b[\w\']+\b', line)

    for word in words:
        pass

    # Clean word: remove punctuation, lowercase

    # Filter: minimum length 3, alphabetic only, not a stop word
    if len(word) >= 3 and word.isalpha() and word not in STOP_WORDS:
        pass