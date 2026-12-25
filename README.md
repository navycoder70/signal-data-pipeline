# Signal · batch data quality

[Interactive demo](https://navycoder70.github.io/signal/?lang=en) · [Türkçe](https://navycoder70.github.io/signal/?lang=tr)

Paste a simple two-column sales batch. IDs use ASCII uppercase letters and digits, up to 12 characters. Counts contain one to six digits. The first valid row wins. Invalid rows and duplicate keys are reported by line number. Outliers remain in totals and exports. The deterministic rule flags absolute distances above k × max(1, MAD), with k=3 by default. It is a review aid for synthetic data.

Run the SQLite pipeline with Python 3.12 and test both implementations with Node 22.

```sh
python pipeline.py web/sample.csv
python -m unittest -v
npm test
python -m http.server 8000 --directory web
```

The CLI replaces an in-memory SQLite table in a transaction and prints JSON. The static demo uses equivalent JavaScript with a 500-row limit and no uploads. Sample expectations are six accepted rows, three rejected rows, 90 units and A05 flagged. Quoted CSV fields are outside this small schema.
