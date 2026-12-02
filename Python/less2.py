def f(n, acc=None):
    if acc == None:
        acc = []
    acc.append(n)
    return acc

print(f(1))
assert f(1) == [1]
print(f(2))
assert f(2) == [2]
print(type(f))
print(id(f))
#print(id(acc))


def inverser_ordre(notes):
    notes_copie = notes.copy()
    notes_copie.sort(reverse=True)
    return notes_copie

assert inverser_ordre([4, 8, 5, 1, 56, 2]) == [56, 8, 5, 2, 4, 1]
