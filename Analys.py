from collections import Counter
import string


def count_words(text):
    return len(text.split())


def count_characters(text):
    return len(text)


def most_frequent_character(text):
    # Spaces are ignored so they don't always win
    chars = [c for c in text if not c.isspace()]
    if not chars:
        return None, 0
    counter = Counter(chars)
    max_count = max(counter.values())
    # In case of a tie, return all characters with the highest count
    top_chars = [c for c, n in counter.items() if n == max_count]
    return top_chars, max_count


def word_frequencies(text):
    # Lowercase and strip punctuation so "Hello," and "hello" count as the same word
    cleaned = [w.strip(string.punctuation).lower() for w in text.split()]
    cleaned = [w for w in cleaned if w]
    return Counter(cleaned)


def main():
    text = input("Enter a string: ")

    if not text.strip():
        print("The string is empty.")
        return

    print("\n--- Analysis ---")

    # 1) Number of words
    print("Number of words:", count_words(text))

    # 2) Number of characters (including spaces)
    print("Number of characters:", count_characters(text))

    # 3) Most frequent character
    chars, count = most_frequent_character(text)
    print(f"Most frequent character(s): {', '.join(repr(c) for c in chars)} (appears {count} times)")

    # 4) Frequency of each word
    print("Word frequencies:")
    for word, n in word_frequencies(text).items():
        print(f"  {word}: {n}")


if __name__ == "__main__":
    main()
