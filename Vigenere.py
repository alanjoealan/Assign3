#!/usr/bin/env python3
import argparse, sys, string

def vigenere(text, key, decrypt=False, strip=False):
    if not key.isalpha():
        sys.exit("Error: Key must contain only letters (A-Z)")
    key, out, j = key.upper(), [], 0
    if strip:
        text = ''.join(ch for ch in text if ch.isalpha()).upper()
    else:
        text = text.upper()

    for ch in text:
        if ch in string.ascii_uppercase:
            k = ord(key[j % len(key)]) - 65
            p = ord(ch) - 65
            c = (p - k) % 26 if decrypt else (p + k) % 26
            out.append(chr(c + 65))
            j += 1
        else:
            out.append(ch)
    return ''.join(out)

def main():
    p = argparse.ArgumentParser(description="Vigenère cipher tool")
    p.add_argument("mode", choices=["encrypt","decrypt"])
    p.add_argument("--key", required=True)
    p.add_argument("--infile", required=True)
    p.add_argument("--outfile", required=True)
    p.add_argument("--strip", action="store_true", help="Remove non-letters before processing")
    a = p.parse_args()

    text = open(a.infile).read()
    res = vigenere(text, a.key, decrypt=(a.mode=="decrypt"), strip=a.strip)
    open(a.outfile,"w").write(res)
    print(f"{a.mode.capitalize()}ed text written to {a.outfile}")

if __name__ == "__main__":
    main()
