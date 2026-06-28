# ws

ws (workspace) is a lightweight command-line tool for organizing data analysis projects and tutorials using filesystem metadata instead of folder naming conventions.

`ws` creates a consistent project structure, stores searchable metadata in `meta.yaml`, and provides commands for listing, searching, archiving, and summarizing your work.

---

## Features

* Create standardized project and tutorial directories
* Store project metadata in `meta.yaml`
* Generate project `README.md` and `.gitignore`
* Search by project name or tags
* View workspace statistics
* Archive completed work
* Global installation using `pipx`

---

## Installation

### Clone the repository

```bash
git clone git@github.com:brianbakerx/ws-tool.git
cd ws-tool
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -e .
```

or install globally using `pipx`:

```bash
pipx install -e .
```

Verify installation:

```bash
ws stats
```

---

## Workspace Structure

```
~/workspace/
├── projects/
├── tutorials/
└── archive/
```

Each project or tutorial contains:

```
project_name_ab12/
├── data/
│   ├── raw/
│   ├── processed/
│   └── databases/
├── docs/
├── notebooks/
├── reports/
│   ├── figures/
│   └── tables/
├── src/
│   ├── sql/
│   ├── python/
│   ├── r/
│   └── shell/
├── meta.yaml
├── README.md
└── .gitignore
```

---

## Metadata

Each project stores metadata in `meta.yaml`.

Example:

```yaml
title: Online Retail Analysis
type: tutorial

tags:
  - sql
  - duckdb
  - python

source:
  name: Data with Baraa
  type: youtube
  url: https://...

created: 2026-06-25
status: active
```

---

## Commands

Create a project:

```bash
ws new project
```

Create a tutorial:

```bash
ws new tutorial
```

List everything:

```bash
ws list
```

Detailed listing:

```bash
ws list --details
```

Search:

```bash
ws search sql
```

Statistics:

```bash
ws stats
```

Archive:

```bash
ws archive tutorial online_retail_ab12
```

---

## Philosophy

`ws` treats the filesystem as storage and `meta.yaml` as the source of truth.

Rather than encoding information into folder names, metadata is stored in YAML, making projects easier to search, organize, and extend over time.

---

## Future Ideas

* Template support
* Structured metadata search
* Project health checks
* Additional statistics
* User-configurable templates

---

## License

MIT
