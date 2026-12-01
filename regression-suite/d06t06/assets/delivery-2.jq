(["rule","targets","prerequisites","review"]|@csv),(.rule_register[]|[.rule,(.targets|join(";")),(.prerequisites|join(";")),.review]|@csv)
