# Operational contract

This instruction-only native jq planner uses exact byte comparison rather than a weak-checksum prefilter. It preserves the copy/literal contract and byte offsets. It plans only; no delta is applied to a production artifact.
