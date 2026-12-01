["operation","old_offset","byte_length","literal_json"],(.operations[]|if has("copy") then ["copy",.copy,.length,""] else ["literal","",(.literal|utf8bytelength),(.literal|tojson)] end)|@csv
