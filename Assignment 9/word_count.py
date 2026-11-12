import os
import string

INPUT_FILE = 'text.txt'

def main():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), INPUT_FILE)

    try:
        with open(path, 'r') as input_file:
            text = input_file.read()
    except FileNotFoundError:
        print(f"Could not find '{INPUT_FILE}'.")
        return
    except OSError as error:
        print(f"Could not read '{INPUT_FILE}': {error}")
        return

    words = []
    for word in text.split():
        word = word.strip(string.punctuation).lower()
        if word:  # Skip anything that was only punctuation.
            words.append(word)


    unique_words = set(words)

    word_count = {}
    for word in unique_words:
        word_count[word] = words.count(word)


    print(f'{"Word":<20}Occurrences')
    print('-' * 31)
    for word in sorted(word_count):
        print(f'{word:<20}{word_count[word]}')

if __name__ == '__main__':
    main()  