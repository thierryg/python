"""Handy standard-library containers."""
from collections import Counter, defaultdict, deque

words = "the quick brown fox the lazy dog the end".split()
print(Counter(words).most_common(2))

groups: dict[str, list[str]] = defaultdict(list)
for w in words:
    groups[w[0]].append(w)
print(dict(groups))

q: deque[int] = deque([1, 2, 3])
q.appendleft(0)
q.append(4)
print(list(q))
