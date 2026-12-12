import re

def abbreviate(words):
    # Replace hyphens with spaces so hyphenated words split properly
    cleaned = words.replace('-', ' ')
    
    # Remove all punctuation except letters and spaces
    cleaned = re.sub(r'[^a-zA-Z\s]', '', cleaned)
    
    # Split into words, grab the first letter of each, and convert to uppercase
    return ''.join(word[0].upper() for word in cleaned.split())
