# Configuration Status Accounting (CSA)

CSA keeps a list of what changed, who changed it, and when.

| Task | Commit | Change |
|---|---|---|
| Corrective Maintenance | 4f6d6a9 | multiply quantity by price |
| Adaptive Maintenance | ee84f08 | use Decimal for money sums |
| Perfective Maintenance | 27ccbe2 | show a clear stock table |
| Preventive Maintenance | b8c2a02 | split data checks into small functions |

## Branches and releases

- main holds the first stock app.
- dev holds all four maintenance tasks.
- v1.0 marks the stock app after these tasks.

## Audit

The total was checked by hand: 10 x 500 + 20 x 100 + 3 x 5000 = 22000.
The app gives 22000.00. An empty list gives zero.
The commit names show which task each change belongs to.

## Save and view logs

```powershell
git log --pretty=format:"%h | %an | %ad | %s" --date=iso-strict
git log --oneline
git log --graph --oneline --decorate --all
git branch --all
git tag -n
```

changelog.txt lists the commits made before this CSA note. The note itself
is a later commit, so it is not part of its own saved log.
