# postfiatd address codec and base58check evidence

Pinned upstream commit: 0085a1ff885d6a446369cf73a4430f75af22be55

harness.py is a stdlib-only synthetic model of the text-encoding layer. It does not execute postfiatd.

## Claims

- Alphabet: the 58-symbol Ripple alphabet starts with r and excludes 0, O, I, l. Literal upstream excerpt (src/libxrpl/protocol/tokens.cpp:142-143): `char const* alphabet = "rpshnaf39wBUDNEGHJKLM4PQRST7VWXYZ2bcdeCg65jkm8oFqi1tuvAxyz";` Case alphabet-first, expected value r.
- Reverse map: characters outside the alphabet map to -1 (src/libxrpl/protocol/tokens.cpp:145-152). Case invalid-char-rejected, expected True.
- Checksum: double SHA-256, first 4 bytes (src/libxrpl/protocol/tokens.cpp:174-196; digest2 hashes the digest again and checksum returns the first 4 bytes). Case checksum-length, expected 4.
- Token types: AccountID=0, NodePublic=28, NodePrivate=32, AccountPublic=35, AccountSecret=34 (include/xrpl/protocol/tokens.h:34-43). Case type-account, expected 0.
- Layout (model): one prefix byte, payload, then 4 checksum bytes, base58-encoded; leading zero bytes become leading r characters. Cases leading-zero (expected rr prefix), account-roundtrip, wrong-type-rejected, bad-checksum-rejected, short-rejected.

## Scope limits

Model-only claims are labeled model. Payload lengths in cases are illustrative. No keys, secrets, or live account data are included; all payloads are synthetic byte patterns.
