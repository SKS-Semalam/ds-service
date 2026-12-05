"""Minimal notebook builder + executor (no jupyter available).

Usage (dari root repo):
  python tools/nbrun.py tools/notebook_source.py Go_Saudagar_EDA_Risk_Model.ipynb
cells.py uses markers:
  # %% [markdown]   -> following comment block (lines starting with '# ') becomes markdown
  # %%              -> code cell
Code cells are executed sequentially in one namespace; stdout, last-expression
DataFrame/values and matplotlib figures are captured into the .ipynb outputs.
"""
import ast, base64, hashlib, io, json, os, sys, contextlib, traceback

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def parse(src):
    cells, cur, kind = [], [], None
    for line in src.splitlines():
        if line.startswith("# %%"):
            if kind is not None:
                cells.append((kind, cur))
            kind = "markdown" if "[markdown]" in line else "code"
            cur = []
        else:
            cur.append(line)
    if kind is not None:
        cells.append((kind, cur))
    out = []
    for kind, lines in cells:
        while lines and not lines[-1].strip():
            lines.pop()
        while lines and not lines[0].strip():
            lines.pop(0)
        if kind == "markdown":
            lines = [l[2:] if l.startswith("# ") else l.lstrip("#") for l in lines]
        out.append((kind, "\n".join(lines)))
    return out


def run_code(code, ns):
    outputs = []
    buf = io.StringIO()
    tree = ast.parse(code)
    last_expr = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last_expr = ast.Expression(tree.body.pop().value)
    with contextlib.redirect_stdout(buf):
        exec(compile(tree, "<cell>", "exec"), ns)
        val = eval(compile(last_expr, "<cell>", "eval"), ns) if last_expr else None
    text = buf.getvalue()
    if text:
        outputs.append({"output_type": "stream", "name": "stdout", "text": text})
    for num in plt.get_fignums():
        fig = plt.figure(num)
        b = io.BytesIO()
        fig.savefig(b, format="png", dpi=100, bbox_inches="tight")
        outputs.append({"output_type": "display_data", "metadata": {},
                        "data": {"image/png": base64.b64encode(b.getvalue()).decode(),
                                 "text/plain": "<Figure>"}})
    plt.close("all")
    if val is not None:
        data = {"text/plain": repr(val)}
        if hasattr(val, "to_html"):
            data["text/html"] = val.to_html()
            data["text/plain"] = val.to_string() if hasattr(val, "to_string") else repr(val)
        outputs.append({"output_type": "execute_result", "execution_count": None,
                        "metadata": {}, "data": data})
    return outputs


def main(src_path, out_path):
    cells = parse(open(src_path, encoding="utf-8").read())
    ns = {"__name__": "__main__"}
    nb_cells, n = [], 0
    os.chdir(os.path.dirname(os.path.abspath(out_path)))
    for kind, body in cells:
        if kind == "markdown":
            nb_cells.append({"cell_type": "markdown", "metadata": {}, "source": body})
            continue
        n += 1
        try:
            outs = run_code(body, ns)
        except Exception:
            print(f"--- ERROR in code cell {n} ---\n{body[:400]}", file=sys.stderr)
            traceback.print_exc()
            sys.exit(1)
        for o in outs:
            if o["output_type"] == "execute_result":
                o["execution_count"] = n
        nb_cells.append({"cell_type": "code", "execution_count": n, "metadata": {},
                         "outputs": outs, "source": body})
        print(f"cell {n} ok", file=sys.stderr)
    for i, c in enumerate(nb_cells):          # cell id wajib di nbformat 4.5
        c["id"] = hashlib.md5(str(i).encode()).hexdigest()[:8]
    nb = {"cells": nb_cells, "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": sys.version.split()[0]}},
        "nbformat": 4, "nbformat_minor": 5}
    json.dump(nb, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
