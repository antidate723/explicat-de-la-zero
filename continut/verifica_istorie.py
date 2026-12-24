"""Reface experiențele din istorie.md. Datele istorice se verifică în surse."""
import hashlib
import hmac
import math
import re
import string
from collections import Counter
from fractions import Fraction
from itertools import count
from pathlib import Path

pagina = Path(__file__).with_name("istorie.md")
text = pagina.read_text(encoding="utf-8") if pagina.exists() else ""


def check(actual, expected):
    if actual != expected:
        raise AssertionError(f"Calculat {actual!r}, așteptat {expected!r}")
    return actual


def printed(value):
    if text and str(value) not in text:
        raise AssertionError(f"Lipsește din lecție {value!r}")


def grouped(number):
    printed(f"{number:,}".replace(",", r"\,"))


def residues(base, modulus, powers):
    return [pow(base, exponent, modulus) for exponent in powers]


message = b"DOUA MONEDE"
letters = message.decode().replace(" ", "")
alphabet = string.ascii_uppercase
size = len(alphabet)
values = list(map(alphabet.index, letters))
check(values, [3, 14, 20, 0, 12, 14, 13, 4, 3, 4])
printed(" ".join(map(str, values)))
width = check(len(letters) // 2, 5)
strip = "".join(a+b for a, b in zip(letters[:width], letters[width:]))
printed(strip)
check(strip[::2] + strip[1::2], letters)


def shift(data, key, direction=1):
    return "".join(alphabet[(alphabet.index(ch) + direction *
                    alphabet.index(key[i % len(key)])) % size]
                   for i, ch in enumerate(data))


for key in ("D", "ANA", "XQJLBURKCF"):
    encrypted = shift(letters, key)
    printed(encrypted)
    check(shift(encrypted, key, -1), letters)
caesar = shift(letters, "D")
printed(" ".join(str(alphabet.index(ch)) for ch in caesar))
check(shift("Z", "D"), "C")
check(shift("G", "C", -1), "E")
check(shift("B", "X", -1), "E")
for ch in "DOE":
    check(Fraction(letters.count(ch), len(letters)), Fraction(1, 5))
check(sorted(Counter(letters).values()), sorted(Counter(caesar).values()))
check(divmod(7, 3), (2, 1))
for m in alphabet:
    check(len({shift(m, k) for k in alphabet}), size)
grouped(size ** len(letters))
orders = check(5 * 4 * 3, 60)
positions = size ** 3
grouped(positions)
pairs = math.factorial(size) // (math.factorial(size-20) * 2**10 * math.factorial(10))
grouped(pairs)
grouped(orders * positions * pairs)

p, g, a, b = 23, 5, 6, 15
A, B = pow(g, a, p), pow(g, b, p)
check((A, B), (8, 19))
for base, row in [(g, [5, 2, 4, 16]), (B, [19, 16, 3, 9]), (A, [8, 18, 2, 4])]:
    check(residues(base, p, [1, 2, 4, 8]), row)
    for i, val in enumerate(row[1:]):
        check(row[i]**2 % p, val)
check(16*4*2*5, 640)
check(4*2*18*8, 1152)
check(3*16, 48)
secret = check(pow(B, a, p), pow(A, b, p))
check(secret, 2)
check(pow(g, a*b, p), secret)
check((len(message), len(message)*8, len(message)*8-64), (11, 88, 24))
check(128//8, 4*4)
for byte in (message[0], secret, message[0] ^ secret):
    printed(f"{byte:08b}")
check(message[0] ^ secret ^ secret, 68)

prime1, prime2, e = 5, 11, 3
n = prime1*prime2
period = (prime1-1)*(prime2-1)
d = pow(e, -1, period)
check((n, period, e*d, d), (55, 40, 81, 27))
check([3*i % prime1 for i in range(1, prime1)], [3, 1, 4, 2])
for number in range(n):
    check(pow(pow(number, e, n), d, n), number)
m = values[0]
cipher = check(pow(m, e, n), 27)
check(residues(cipher, n, [2, 4, 8, 16]), [14, 31, 26, 16])
acc = 1
for exponent, expected in zip([16, 8, 2, 1], [16, 31, 49, 3]):
    acc = check(acc * pow(cipher, exponent, n) % n, expected)
signature = check(pow(m, d, n), 42)
check(pow(signature, e, n), m)
mask = 2
inverse = check(pow(mask, -1, n), 28)
hidden = check(m * pow(mask, e, n) % n, 24)
signed_hidden = check(pow(hidden, d, n), 29)
check(signed_hidden * inverse % n, signature)
check(1-1, 0)
check(2-2, 0)
check(m**3 + 2*m + 2, 35)
check([y for y in range(17) if y*y % 17 == 35 % 17], [1, 16])

base, order, x, r, challenge = 2, 11, a, 4, 2
check(divmod(base**order, p), (89, 1))
public = pow(base, x, p)
commitment = pow(base, r, p)
response = (r + challenge*x) % order
check((public, commitment, response), (18, 16, 5))
check(pow(base, response, p), 9)
check(commitment * pow(public, challenge, p) % p, 9)
check(pow(base, response+1, p), 18)


def sha(data):
    return hashlib.sha256(data).digest()


for data, first, expected in [(message, 30, 39), (message+b".", 185, 52)]:
    digest = sha(data)
    printed(digest.hex())
    check((len(digest)*8, len(digest.hex()), digest[0]), (256, 64, first))
    u = 0
    steps = []
    for digit in digest.hex():
        u = (16*u + int(digit, 16)) % n
        steps.append(u)
    check(u, int.from_bytes(digest, "big") % n)
    check(u, expected)
    if data == message:
        check(steps[:3], [1, 30, 0])
        signed = check(pow(u, d, n), 19)
        check(pow(signed, e, n), u)
    else:
        check(pow(signed, e, n) == u, False)

key = str(secret).encode()
check(key, bytes([50]))
block = key.ljust(hashlib.sha256().block_size, b"\0")
inner = bytes(v ^ 0x36 for v in block)
outer = bytes(v ^ 0x5c for v in block)
tag = check(sha(outer + sha(inner + message)), hmac.digest(key, message, "sha256"))
printed(tag.hex())
for i in count():
    stamp = sha(message + str(i).encode()).hex()
    if stamp.startswith("0"):
        break
printed(stamp)
check((i, i+1), (9, 10))
check(1 / (1 - Fraction(15, 16)), 16)

print("OK — toate calculele.")

# Verifică și transcrierea în pagina din proiect.
check(len(re.findall(r"^# ", text, re.M)), 1)
sections = re.findall(r"^## (\d+)\. ", text, re.M)
check(list(map(int, sections)), list(range(1, len(sections)+1)))
for section in sections:
    subs = re.findall(rf"^### {section}\.(\d+)\. ", text, re.M)
    check(list(map(int, subs)), list(range(1, len(subs)+1)))
check(re.findall(r"^\[\[DEMO:(.+?)\]\]$", text, re.M), ["cezar", "schimb"])
for slug in ("crypto", "retea", "altcoin", "piata", "scam"):
    printed(f"]({slug}.html)")
drawings = re.findall(r"^```text\n(.*?)^```$", text, re.M | re.S)
check(text.count("```"), 2*len(drawings))
for drawing in drawings:
    for line in drawing.splitlines():
        if len(line) > 72 or "\t" in line:
            raise AssertionError(line)
for left, right in [(r"\(", r"\)"), (r"\[", r"\]")]:
    check(text.count(left), text.count(right))
print(f"OK — {len(sections)} secțiuni, {len(drawings)} desene, ambele demonstrații.")
print("OK — cifruri, Enigma, schimb de chei, RSA, Chaum, curbă, Schnorr.")
print("OK — SHA-256, semnătura biletului, HMAC și timbrul de lucru.")
