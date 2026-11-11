# Inventory Manager - Lab 3

This app shows a stock list and its total value.

```powershell
python app.py
```

Use Python 3.12 or later. No extra packages are needed.

## What each file does

| File | Job |
|---|---|
| inventory.py | Holds each item name, quantity, and price. |
| app.py | Shows the stock table and total value. |
| utils/helpers.py | Checks the stock data and finds its total value. The guide allows this optional helper module. |
| utils/__init__.py | Marks utils as a Python package. Optional support file. |
| requirements.txt | States the setup needs. |
| README.md | Explains the files and run steps. |
| changelog.txt | Saves commit IDs, authors, dates, and notes. |
| STATUS_ACCOUNTING.md | Links each maintenance task to its commit. A separate file is optional because the report has this table too. |
| report.pdf | The one report for all four labs. |
| .gitignore | Skips files made when Python runs. Optional setup file. |
| .gitattributes | Tells Git that PDF and image files are not plain text. Optional setup file. |

The work is on dev. The release tag is v1.0.
The sample total is 22000.00. An empty list has value zero.

## Shots asked for in Lab 3

Show these Git commands, the branch structure, and the commit history:

```powershell
git log --oneline
git log --graph --oneline --decorate --all
```

The guide also asks for a saved change log with authors and dates.
That is in changelog.txt. It does not name a separate screenshot of
that file or a stock output screenshot as a required shot.
