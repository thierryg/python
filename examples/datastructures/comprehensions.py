"""List / dict / set comprehensions and a generator expression."""
squares = [x * x for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
index = {word: len(word) for word in ["red", "green", "blue"]}
unique = {c for c in "abracadabra"}
total = sum(x * x for x in range(1000))   # lazy generator expression

print(squares)
print(evens)
print(index)
print(sorted(unique))
print(total)
