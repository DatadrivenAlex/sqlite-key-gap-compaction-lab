# SQLite Key Gap Compaction

Summarize missing integer IDs as compact closed intervals without generating every possible ID.

## How it works

SQL selects distinct observations within the bounds and sorts them; LAG compares adjacent keys after adding boundary sentinels. Empty and duplicate observations have defined behavior.

## Run the demo

Requires Python 3.11+ and no third-party packages.

```sh
python demo.py
python -m unittest -v
```

Expected demo output:

```text
[(1, 1), (4, 6), (8, 10)]
```

## Scope

Educational offline demo with synthetic examples. No external services, real user data, or live model calls. Designed for integer source keys and bounded ranges. Missing IDs are not automatically errors: rollbacks and deliberate gaps are normal in many systems.
