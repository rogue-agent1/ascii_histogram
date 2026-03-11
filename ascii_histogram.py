#!/usr/bin/env python3
"""ASCII histogram — zero dependencies."""
import sys

def histogram(data, bins=10, width=50, char='█'):
    if not data: return ""
    lo, hi = min(data), max(data)
    if lo == hi: hi = lo + 1
    step = (hi - lo) / bins
    counts = [0] * bins
    for v in data:
        idx = min(int((v - lo) / step), bins - 1)
        counts[idx] += 1
    mx = max(counts) or 1
    lines = []
    for i, c in enumerate(counts):
        lo_edge = lo + i * step
        hi_edge = lo_edge + step
        bar = char * int(c / mx * width)
        lines.append(f"{lo_edge:8.2f} | {bar} {c}")
    return '\n'.join(lines)

def test():
    import random; random.seed(42)
    data = [random.gauss(50, 15) for _ in range(1000)]
    h = histogram(data)
    print(h)
    lines = h.strip().split('\n')
    assert len(lines) == 10
    # Bell curve: middle bins should have more than edge bins
    counts = [int(l.split()[-1]) for l in lines]
    assert counts[4] + counts[5] > counts[0] + counts[9], "Should be bell-shaped"
    print("\nAll tests passed!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "test":
        data = [float(x) for x in sys.argv[1:]]
        print(histogram(data))
    else:
        test()
