from pathlib import Path

import matplotlib
import nbformat


matplotlib.use("Agg")

root = Path.cwd()
notebook_path = root / "lab03" / "lab03_surname.ipynb"
notebook = nbformat.read(notebook_path, as_version=4)
namespace = {"__name__": "__main__"}

code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
for number, cell in enumerate(code_cells, start=1):
    source = cell.source
    try:
        compiled = compile(source, f"{notebook_path} [code cell {number}]", "exec")
        exec(compiled, namespace)
    except Exception as error:
        raise RuntimeError(f"Validation failed in code cell {number}: {error}") from error

chart_path = root / "lab03" / "fib_calls.png"
if not chart_path.is_file() or chart_path.stat().st_size == 0:
    raise RuntimeError("The Fibonacci chart was not created.")

print(f"Validated {len(code_cells)} code cells successfully.")
print(f"Chart: {chart_path} ({chart_path.stat().st_size} bytes)")