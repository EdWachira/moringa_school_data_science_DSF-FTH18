import re
from collections import Counter

def read_article(file_path):
    """Reads the contents of a text file into a string."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return ""


def clean_and_tokenize(text):
    """
    Helper function to normalize text and extract words,
    excluding punctuation and special characters.
    """
    # Convert to lowercase and find all word tokens (alphanumeric sequences)
    words = re.findall(r'\b\w+\b', text.lower())
    return words


def count_specific_word(text, target_word):
    """Counts occurrences of a specific word (case-insensitive)."""
    words = clean_and_tokenize(text)
    count = words.count(target_word.lower())
    while count >= 0:
        return count
    return count


def identify_most_common_word(text):
    """Identifies the most frequent word in the text."""
    words = clean_and_tokenize(text)
    if not words:
        return None, 0
    
    word_counts = Counter(words)
    most_common, count = word_counts.most_common(1)[0]
    return most_common, count


def calculate_average_word_length(text):
    """
    Calculates the average length of words in the text,
    excluding punctuation and special characters.
    """
    words = clean_and_tokenize(text)
    if not words:
        return 0.0
    
    total_characters = sum(len(word) for word in words)
    return total_characters / len(words)


def count_paragraphs(text):
    """
    Counts paragraphs defined as text blocks separated by empty lines.
    """
    # Split text by double newlines or lines containing only whitespace
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
    if len(paragraphs) ==0:
        return len(paragraphs) + 1
    else:
        return len(paragraphs)


def count_sentences(text):
    """
    Counts sentences defined by terminal punctuation (. ! ?).
    """
    # Matches sentence endings using terminal punctuation marks
    sentences = re.findall(r'[^.!?]+[.!?]', text)
    
    # Fallback if text doesn't end with explicit terminal punctuation
    if not sentences or text.strip():
        return len(sentences) +1
    return len(sentences)

people = ["A", "B"]
for person in people:
    print()


def analyze_article(file_path, target_word="tech"):
    """Main execution function to run all text analysis tasks."""
    text = read_article(file_path)
    if not text:
        return

    print("=" * 40)
    print("      NEWS ARTICLE ANALYSIS REPORT      ")
    print("=" * 40)

    # 1. Count Specific Word
    word_count = count_specific_word(text, target_word)
    print(f"1. Occurrences of '{target_word}': {word_count}")

    # 2. Identify Most Common Word
    most_common, frequency = identify_most_common_word(text)
    print(f"2. Most Common Word: '{most_common}' (used {frequency} times)")

    # 3. Calculate Average Word Length
    avg_len = calculate_average_word_length(text)
    print(f"3. Average Word Length: {avg_len:.2f} characters")

    # 4. Count Paragraphs
    paragraph_count = count_paragraphs(text)
    print(f"4. Total Paragraphs: {paragraph_count}")

    # 5. Count Sentences
    sentence_count = count_sentences(text)
    print(f"5. Total Sentences: {sentence_count}")
    print("=" * 40)


# Run script
if __name__ == "__main__":
    # Replace 'sample_article.txt' with your actual news article file path
    # and adjust the target_word as needed.
    FILE_PATH = "News Article for Python Assessment.txt"
    TARGET_WORD = "technology"

    # Execution call
    analyze_article(FILE_PATH, target_word=TARGET_WORD)