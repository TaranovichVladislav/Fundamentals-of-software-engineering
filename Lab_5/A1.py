def remove_brackets(text):
    while '(' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        text = text[:left] + text[right + 1:]
    return ' '.join(text.split())
text = input("Введите текст: ")
print(remove_brackets(text))