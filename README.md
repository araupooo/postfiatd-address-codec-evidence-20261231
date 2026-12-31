# postfiatd address codec evidence

Technical evidence pack for the postfiatd base58check text-encoding layer, pinned to upstream commit 0085a1ff885d6a446369cf73a4430f75af22be55.

Contents: REPORT.md (claims with file:line citations), INDEX.md (claim-to-case table), harness.py (stdlib-only synthetic model; does not execute postfiatd), verify_upstream.sh, ci-evidence.md, logs/, MANIFEST.sha256.

Run:

    python3 harness.py
    bash verify_upstream.sh
    sha256sum -c MANIFEST.sha256
