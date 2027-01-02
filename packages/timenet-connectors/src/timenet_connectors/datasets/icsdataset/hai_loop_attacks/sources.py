"""Where the examples table comes from: one Hugging Face dataset revision, pinned by commit and SHA-256.

These constants are the only place that names the table. To move the pin, change them here.
"""

EXAMPLES_REPO = "night-shift-data/hai-loop-attacks"
"""The Hugging Face dataset repo that publishes the table under CC BY-SA 4.0."""
EXAMPLES_REVISION = "e1d9b981a577819b4409baae19335afad7a77cd8"
"""The commit of :data:`EXAMPLES_REPO` that holds the table."""
EXAMPLES_FILENAME = "examples.csv.gz"
"""The table of loop examples: one row per example, no series values."""
EXAMPLES_SHA256 = "ccb9b244e12d8055e8d3d2c2969a095512406e4fa77d828611bb65085c8d2bc5"
"""SHA-256 of the table file as published, gzip bytes included."""
