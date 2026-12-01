# Dispatch decision policy

Each cargo item can be selected once. Reserve required items before optional optimization. Required weight exceeding capacity is an unresolved manifest conflict and stops the run. Zero-weight items can be selected once; nonnegative values permit deferring zero-value optional items in a tie.

For optional proposals, maximize supplied value, then minimize actual loaded weight, then prefer the lexicographically earliest tuple of source indices. Source indices are zero-based rows excluding the CSV header. A value is an input priority measure, not an inferred business or safety judgment.

The capacity frontier is a sensitivity artifact over one integer capacity axis. It does not encode physical loading geometry, multiple vehicle compartments or dangerous-goods restrictions.
