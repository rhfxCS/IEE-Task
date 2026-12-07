def repeatLetters(word, number):
    if type(word) != str or type(number) != int or number < 1:
        raise Exception("Invalid input")
    new_word = ""
    for letter in word:
        new_word = new_word + (letter * number)
    return new_word



print(repeatLetters("Hi", 3))
print(repeatLetters("AB", 2))
