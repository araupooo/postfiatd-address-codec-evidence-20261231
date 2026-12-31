# Claim index

Pinned upstream commit: 0085a1ff885d6a446369cf73a4430f75af22be55

| Claim | Case | Expected | Source |
| --- | --- | --- | --- |
| alphabet starts with r | alphabet-first | r | src/libxrpl/protocol/tokens.cpp:142-143 |
| alphabet has 58 symbols | alphabet-length | 58 | src/libxrpl/protocol/tokens.cpp:142-143 |
| invalid character rejected | invalid-char-rejected | True | src/libxrpl/protocol/tokens.cpp:145-152 |
| checksum is 4 bytes | checksum-length | 4 | src/libxrpl/protocol/tokens.cpp:174-196 |
| AccountID prefix is 0 | type-account | 0 | include/xrpl/protocol/tokens.h:34-43 |
| NodePublic prefix is 28 | type-node-public | 28 | include/xrpl/protocol/tokens.h:34-43 |
| leading zero bytes become rr | leading-zero | rr | model |
| account payload roundtrips | account-roundtrip | bytes 0..19 | model |
| wrong type rejected | wrong-type-rejected | True | model |
| corrupted checksum rejected | bad-checksum-rejected | True | model |
| too short token rejected | short-rejected | True | model |
