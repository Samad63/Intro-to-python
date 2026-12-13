print(ord("A"), ord("a"), chr(66))
word = "\u0928\u092e\u0938\u094d\u0924\u0947"
print(len(word)) # code points
print(len(word.encode("utf-8"))) # bytes
print([hex(ord(c)) for c in "Hi!"])
print(f"U+{ord(chr(0x20B9)):04X}") # rupee sign