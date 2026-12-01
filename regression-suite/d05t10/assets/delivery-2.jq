"graph topology {\n"+(.old_edges|map("  "+(.[0]|tostring|tojson)+" -- "+(.[1]|tostring|tojson)+";\n")|join(""))+"}\n"
