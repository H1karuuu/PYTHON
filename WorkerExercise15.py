def unique_words(sentence):
    word = ""
    seen = set()
    printed = set()

    print("\nUnique words in the sentence:")
    for char in sentence:
        if char.isspace():
            if word:
                if word not in printed:
                    print(word)
                    printed.add(word)
                seen.add(word)
                word = ""
        else:
            word += char

    if word:
        if word not in printed:
            print(word)
            printed.add(word)
        seen.add(word)

    return seen