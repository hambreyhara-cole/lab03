from pathlib import Path

import nbformat
from nbclient import NotebookClient


root = Path.cwd()
path = root / "lab03" / "lab03_surname.ipynb"
notebook = nbformat.read(path, as_version=4)
client = NotebookClient(notebook, timeout=180, kernel_name="python3", resources={"metadata": {"path": str(root)}})
client.execute()
nbformat.write(notebook, path)

errors = []
for index, cell in enumerate(notebook.cells, start=1):
    for output in cell.get("outputs", []):
        if output.output_type == "error":
            errors.append((index, output["ename"], output["evalue"]))

if errors:
    raise RuntimeError(f"Notebook execution errors: {errors}")

print(f"Executed {path} successfully ({len(notebook.cells)} cells).")