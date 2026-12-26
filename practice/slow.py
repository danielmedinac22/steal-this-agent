def unique_sorted(items):
    out = []
    for x in items:
        if x not in out:
            out.append(x)
    for i in range(len(out)):
        for j in range(len(out) - 1):
            if out[j] > out[j + 1]:
                out[j], out[j + 1] = out[j + 1], out[j]
    return out
