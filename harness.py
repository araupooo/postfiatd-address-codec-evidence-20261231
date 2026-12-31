import hashlib

ALPHABET = "rpshnaf39wBUDNEGHJKLM4PQRST7VWXYZ2bcdeCg65jkm8oFqi1tuvAxyz"
TYPES = {"AccountID": 0, "NodePublic": 28, "NodePrivate": 32, "AccountPublic": 35, "AccountSecret": 34}

def checksum(data):
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()[:4]

def encode_raw(data):
    n = int.from_bytes(data, "big") if data else 0
    out = ""
    while n > 0:
        n, r = divmod(n, 58)
        out = ALPHABET[r] + out
    pad = len(data) - len(data.lstrip(b"\x00"))
    return ALPHABET[0] * pad + out

def decode_raw(text):
    if any(c not in ALPHABET for c in text):
        raise ValueError("invalid character")
    n = 0
    for c in text:
        n = n * 58 + ALPHABET.index(c)
    body = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    pad = len(text) - len(text.lstrip(ALPHABET[0]))
    return b"\x00" * pad + body

def encode_token(type_name, payload):
    if type_name not in TYPES:
        raise ValueError("unknown type")
    data = bytes([TYPES[type_name]]) + payload
    return encode_raw(data + checksum(data))

def decode_token(text, type_name):
    raw = decode_raw(text)
    if len(raw) < 6:
        raise ValueError("too short")
    data, given = raw[:-4], raw[-4:]
    if checksum(data) != given:
        raise ValueError("bad checksum")
    if data[0] != TYPES[type_name]:
        raise ValueError("wrong type")
    return data[1:]

def rejected(fn):
    try:
        fn()
        return False
    except ValueError:
        return True

cases = []
def case(cid, desc, got, expected):
    cases.append((cid, desc, got, expected))

case("alphabet-length", "alphabet has 58 symbols", len(ALPHABET), 58)
case("alphabet-first", "alphabet[0] is r", ALPHABET[0], "r")
case("alphabet-unique", "alphabet symbols unique", len(set(ALPHABET)), 58)
case("alphabet-excludes-zero", "digit 0 excluded", "0" in ALPHABET, False)
case("alphabet-excludes-capital-o", "capital O excluded", "O" in ALPHABET, False)
case("alphabet-excludes-capital-i", "capital I excluded", "I" in ALPHABET, False)
case("alphabet-excludes-lower-l", "lowercase l excluded", "l" in ALPHABET, False)
case("type-account", "AccountID prefix 0", TYPES["AccountID"], 0)
case("type-node-public", "NodePublic prefix 28", TYPES["NodePublic"], 28)
case("type-node-private", "NodePrivate prefix 32", TYPES["NodePrivate"], 32)
case("type-account-public", "AccountPublic prefix 35", TYPES["AccountPublic"], 35)
case("type-account-secret", "AccountSecret prefix 34", TYPES["AccountSecret"], 34)
case("checksum-length", "checksum is 4 bytes", len(checksum(b"abc")), 4)
case("checksum-double", "checksum is double sha256 prefix", checksum(b"abc"), hashlib.sha256(hashlib.sha256(b"abc").digest()).digest()[:4])
case("leading-zero", "two leading zero bytes become rr prefix", encode_raw(b"\x00\x00\x01")[:2], "rr")
case("leading-zero-roundtrip", "leading zeros roundtrip", decode_raw(encode_raw(b"\x00\x00\x01")), b"\x00\x00\x01")
case("raw-roundtrip", "raw bytes roundtrip", decode_raw(encode_raw(bytes(range(20)))), bytes(range(20)))
case("account-roundtrip", "account payload roundtrip", decode_token(encode_token("AccountID", bytes(range(20))), "AccountID"), bytes(range(20)))
case("account-prefix-r", "account token starts with r", encode_token("AccountID", bytes(20))[0], "r")
case("node-roundtrip", "node public payload roundtrip", decode_token(encode_token("NodePublic", bytes(range(33))), "NodePublic"), bytes(range(33)))
case("wrong-type-rejected", "wrong type rejected", rejected(lambda: decode_token(encode_token("NodePublic", bytes(33)), "AccountID")), True)
case("invalid-char-rejected", "invalid character 0 rejected", rejected(lambda: decode_raw("r0r")), True)
case("short-rejected", "too short token rejected", rejected(lambda: decode_token("rr", "AccountID")), True)
_good = encode_token("AccountID", bytes(range(20)))
_bad = _good[:-1] + ("r" if _good[-1] != "r" else "p")
case("bad-checksum-rejected", "corrupted checksum rejected", rejected(lambda: decode_token(_bad, "AccountID")), True)
case("empty-raw", "empty bytes encode empty", encode_raw(b""), "")
case("single-zero", "single zero byte encodes r", encode_raw(b"\x00"), "r")
case("decode-r", "r decodes to zero byte", decode_raw("r"), b"\x00")
case("payload-length-preserved", "payload length preserved", len(decode_token(encode_token("AccountSecret", bytes(16)), "AccountSecret")), 16)
case("unknown-type-rejected", "unknown type rejected", rejected(lambda: encode_token("Nope", b"x")), True)
case("distinct-types-distinct-tokens", "same payload different type differs", encode_token("AccountID", bytes(20)) == encode_token("NodePublic", bytes(20)), False)

lines = []
passed = 0
for cid, desc, got, expected in cases:
    ok = got == expected
    passed += 1 if ok else 0
    lines.append(f"case {cid} {'PASS' if ok else 'FAIL'} {desc}")
lines.append(f"cases={len(cases)} passed={passed} failed={len(cases)-passed}")
body = "\n".join(lines) + "\n"
print(body, end="")
print("results_sha256=" + hashlib.sha256(body.encode()).hexdigest())
print("HARNESS OK" if passed == len(cases) else "HARNESS FAIL")
