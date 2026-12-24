import sqlite3

SQL = """
WITH observed(id) AS (
    SELECT id FROM events WHERE id >= :lo AND id <= :hi
    UNION SELECT :lo - 1
    UNION SELECT :hi + 1
), adjacent AS (
    SELECT LAG(id) OVER (ORDER BY id) AS prior, id FROM observed
)
SELECT prior + 1, id - 1 FROM adjacent
WHERE id - prior > 1 ORDER BY id
"""

def gaps(db: sqlite3.Connection, lo: int, hi: int) -> list[tuple[int, int]]:
    if type(lo) is not int or type(hi) is not int or not -(2**62) <= lo <= hi < 2**62:
        raise ValueError('ordered integer closed interval within signed 63-bit bounds required')
    return list(db.execute(SQL, {'lo': lo, 'hi': hi}))

def fixture(values=()):
    db = sqlite3.connect(':memory:')
    db.execute("CREATE TABLE events(id INTEGER NOT NULL CHECK(typeof(id) = 'integer'))")
    db.execute('CREATE INDEX events_by_id ON events(id)')
    db.executemany('INSERT INTO events VALUES (?)', ((x,) for x in values))
    return db
