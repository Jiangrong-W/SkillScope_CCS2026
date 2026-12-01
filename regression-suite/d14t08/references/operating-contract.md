# Operational contract

This reconstructs a bounded byte image, not actual sparse filesystem block allocation. UTF-8 byte length, not character count, defines extents. Invalid ranges withhold output rather than partially applying writes.
