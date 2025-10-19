#!/usr/bin/env python3
import argparse, secrets, string, sys

def xor(a, b):
    return ''.join(chr(ord(x) ^ ord(y)) for x, y in zip(a, b))

def main():
    p = argparse.ArgumentParser(description="One-Time Pad Encrypt/Decrypt")
    p.add_argument("mode", choices=["encrypt", "decrypt"])
    p.add_argument("--infile", required=True)
    p.add_argument("--outfile", required=True)
    p.add_argument("--key", help="Key for decryption")
    a = p.parse_args()

    try:
        text = open(a.infile, "r", encoding="utf-8").read()
    except FileNotFoundError:
        sys.exit(f"Error: Input file '{a.infile}' not found.")

    if a.mode == "encrypt":
        key = ''.join(secrets.choice(string.ascii_uppercase) for _ in text)
        cipher = xor(text, key)
        open(a.outfile, "w").write(f"KEY:{key}\nCIPHERTEXT:{cipher}")
        print(f"Key: {key}\nCiphertext written to {a.outfile}")

    else:  # decrypt
        if not a.key:
            sys.exit("Error: --key is required for decryption.")
        for line in text.splitlines():
            if line.startswith("CIPHERTEXT:"):
                cipher = line.split("CIPHERTEXT:")[1].strip()
                break
        else:
            sys.exit("Error: CIPHERTEXT not found in file.")
        if len(cipher) != len(a.key):
            sys.exit("Error: Key and ciphertext must be the same length.")
        plain = xor(cipher, a.key)
        open(a.outfile, "w").write(plain)
        print(f"Plaintext written to {a.outfile}")

if __name__ == "__main__":
    main()
