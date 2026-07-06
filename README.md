# One-Time Pad Cipher (Python)

A Python implementation of the **One-Time Pad (OTP)** — the only encryption scheme that
is provably *unbreakable* when used correctly. Built for a cryptography lab in **CIT
43100** at Purdue University Indianapolis.

---

## How it works

The OTP encrypts a message by combining each character with a character from a **random
key that is the same length as the message**. Here I work over a 27-symbol alphabet
(`A–Z` plus space) using modular addition:

```
Encrypt:  cᵢ = (pᵢ + kᵢ) mod 27
Decrypt:  pᵢ = (cᵢ − kᵢ) mod 27
```

Because the key is random, as long as the message, and never reused, the ciphertext
reveals **nothing** about the plaintext — that's the mathematical basis for OTP's perfect
secrecy (Shannon, 1949).

## What the program does

1. Prompts for a message (validates it's only `A–Z` and spaces)
2. Generates a fresh random key the same length as the message
3. Encrypts → prints the ciphertext
4. Decrypts the ciphertext back → confirms it matches the original plaintext

```
===Encryption===
Enter your message (A-Z and spaces only): HELLO WORLD

Plaintext : HELLO WORLD
Key       : QMZ TBXKPWA
Ciphertext: XQKEP...
Decrypted : HELLO WORLD
```

## Run it

```bash
python3 otp_cipher.py
```

## Security note (why this is a *learning* implementation)

A true one-time pad is only secure if the key is **truly random**, **kept secret**,
**never reused**, and **as long as the message**. This version uses Python's `random`
module, which is a *pseudo*-random generator and **not cryptographically secure** — fine
for demonstrating the algorithm, but for real use you'd swap in `secrets`/`os.urandom`
and handle secure key exchange. The point of the lab was to understand the math and
mechanics of the cipher.

## Skills demonstrated

`Python` · cryptography · symmetric encryption · modular arithmetic · one-time pad /
perfect secrecy · input validation

---

*Part of my B.S. in Cybersecurity coursework at Purdue University Indianapolis.*
