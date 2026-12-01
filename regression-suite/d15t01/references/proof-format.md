# Inclusion proof wire format

Leaf digest is SHA-256 over artifact bytes. At each row, decode the sibling as 32 bytes. For left, compute SHA-256(sibling || current); for right, SHA-256(current || sibling). There are no domain-separation prefixes in this format; protocols that use prefixed leaves or internal nodes need their own verifier.

CSV rows must have exactly side and hash columns. Digest matching compares decoded bytes. The receipt is an inclusion statement relative to the supplied root and proof, not a digital signature, a freshness claim or an origin claim.
