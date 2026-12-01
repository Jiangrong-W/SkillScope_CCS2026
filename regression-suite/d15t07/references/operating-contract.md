# Operational contract

The bounded review handles one zlib stream and limits output to 10 MB. It does not infer file type or unpack nested archives. No partially decompressed bytes are released on failure.
