"# Receiver decode review\n"+.disposition+"\nDecoded text is in decoded.txt; unresolved bytes are retained in pending.bin.\n"+
"Absolute error offset: "+(.answer.error_offset|tostring)+"\n\n|Chunk bytes|Total received|Pending hex|Error offset|\n|---|---|---|---|\n"+
([.trace[]|"|\(.chunk_bytes)|\(.total_bytes)|\(.pending_hex)|\(.error_offset)|"]|join("\n"))+
"\n\nStrict decoding rejects overlong sequences, surrogate values, invalid continuations and out-of-range scalars. Chunk boundaries never authorize replacement characters.\n"
