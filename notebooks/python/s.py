import nbformat
import re

nb = nbformat.read("Pyth-1.ipynb", as_version=4)

prev_level = None

for i, cell in enumerate(nb.cells):
    if cell.cell_type != "markdown":
        continue

    for line in cell.source.splitlines():
        m = re.match(r"^(#+)\s+", line)
        if m:
            level = len(m.group(1))

            if prev_level and level > prev_level + 1:
                print(
                    f"Cell {i}: jumped from H{prev_level} to H{level}"
                )
                print(line)
                print()

            prev_level = level