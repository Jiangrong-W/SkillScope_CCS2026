"# Binary-mask closing review\nDimensions: \(.width)x\(.height); odd square kernel: \(.kernel).\nChanged pixels: \(.changes|length).\n"+
"Expansion is represented outside the image bounds before erosion and only the final output is cropped. This avoids an implicit zero-padding edge loss. Inspect changed-pixels.csv before using the closed mask; closing may join objects separated by a short gap.\n"
