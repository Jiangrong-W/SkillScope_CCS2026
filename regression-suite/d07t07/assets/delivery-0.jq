(["user","permissions","visited_roles","denied_permissions"]|@csv),(.inheritance[]|[.user,(.effective|join(";")),(.visited|join(";")),(.deny|join(";"))]|@csv)
