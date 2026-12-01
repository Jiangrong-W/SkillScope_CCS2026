# Boundary ownership
Each ordinary bin owns [lower,upper), with the final bin owning [lower,hi]. The exact configured high endpoint is included once in the final bin. Values outside the configured window are excluded with their source identities; do not infer a wider window. Empty input keeps all declared bins.
