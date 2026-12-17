''' Caesar Cipher '''

def caesar(text, k):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 65 if ch.isupper() else 97
            ch = chr((ord(ch) - base + k) % 26 + base) 
        result += ch
    return result

s = caesar("Attack at Dawn!", 3)    
print(s, "|", caesar(s, -3))