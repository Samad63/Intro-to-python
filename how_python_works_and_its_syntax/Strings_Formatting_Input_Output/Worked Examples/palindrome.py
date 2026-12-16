for word in ["Malayalam", "Never odd or even", "Python" ]:
    w = word.lower().replace(" ", "")
    verdict = "palindrome" if w == w[::-1] else "Not a palindrome"
    print(f"{word!r:22} -> {verdict}")