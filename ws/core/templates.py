import os


# -----------------------------
# README template
# -----------------------------
def write_readme(path, meta):
    source = meta.get("source") or {}

    content = f"""# {meta.get("title", "Untitled")}

## Project Overview

Brief description of the project goals.

---

## Business Question

What business problem or analytical question is being answered?

Examples:
- What are peak shopping hours?
- Which products generate the most revenue?
- Who are the highest-value customers?

---

## Dataset

### Source

- Name: {source.get("name") or "N/A"}
- Type: {source.get("type") or "N/A"}
- URL: {source.get("url") or "N/A"}

### Description

Describe the dataset contents, grain, and important fields.

---

## Tech Stack

- SQL
- DuckDB
- Python
- Jupyter Notebook
- Matplotlib

---

## Project Structure

```text
data/           Raw, processed, and database files
src/sql/        SQL transformations and analysis
src/python/     Python scripts
notebooks/      Exploratory notebooks
reports/        Charts and outputs
docs/           Notes and documentation
```

---

## Analysis Workflow

1. Data quality assessment
2. Data cleaning
3. Exploratory analysis
4. Visualization
5. Business insights and recommendations

---

## Key Findings

Document important analytical discoveries here.

---

## Visualizations

Add charts/screenshots from reports/.

---

## Future Improvements

Potential next analyses:
- Customer segmentation
- Basket analysis
- Retention analysis
- Forecasting
"""

    with open(os.path.join(path, "README.md"), "w") as f:
        f.write(content)


# -----------------------------
# .gitignore template
# -----------------------------
def write_gitignore(path):
    content = """# Python
.venv/
__pycache__/
*.pyc

# Jupyter
.ipynb_checkpoints/

# macOS
.DS_Store

# DuckDB
*.duckdb

# Environment variables
.env

# Editors
*.swp
"""

    with open(os.path.join(path, ".gitignore"), "w") as f:
        f.write(content)
