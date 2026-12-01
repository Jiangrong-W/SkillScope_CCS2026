# Decimal cent rounding
Use original decimal strings for both amount and rate. Quantize each product to .01 with ROUND_HALF_EVEN. At an exact half cent choose the even retained cent. Preserve reversals and disclose rounding differences; do not use binary float or an aggregate conversion as a replacement.
