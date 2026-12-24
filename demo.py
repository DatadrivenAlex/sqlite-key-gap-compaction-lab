from lab import *

from contextlib import closing
with closing(fixture([2, 2, 3, 7, 11])) as db:
    print(gaps(db, 1, 10))
