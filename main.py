import os
import sys
sys.setrecursionlimit(10000)


def solve_one(n, grid, cons):
    """Bitmask domains + queue propagation (singleton peer elimination and
    inequality bound pruning through empty cells) + MRV branching."""
    cells = n * n
    full = (1 << (n + 1)) - 2  # bits 1..n
    peers = []
    for r in range(n):
        for c in range(n):
            ps = [r * n + cc for cc in range(n) if cc != c]
            ps += [rr * n + c for rr in range(n) if rr != r]
            peers.append(ps)
    less = [[] for _ in range(cells)]     # less[a] = cells b with a < b
    greater = [[] for _ in range(cells)]  # greater[b] = cells a with a < b
    for a, b in cons:
        less[a].append(b)
        greater[b].append(a)

    dom = [full] * cells
    for i, v in enumerate(grid):
        if v:
            dom[i] = 1 << v

    def propagate(dom, queue):
        peers_l, less_l, greater_l, full_l = peers, less, greater, full
        inq = bytearray(cells)
        for i in queue:
            inq[i] = 1
        head = 0
        while head < len(queue):
            i = queue[head]
            head += 1
            inq[i] = 0
            d = dom[i]
            if d == 0:
                return False
            if d & (d - 1) == 0:  # singleton: remove from peers
                nd = ~d
                for p in peers_l[i]:
                    pd = dom[p]
                    if pd & d:
                        pd &= nd
                        if pd == 0:
                            return False
                        dom[p] = pd
                        if not inq[p]:
                            inq[p] = 1
                            queue.append(p)
            # i < b  =>  b > min(i), and i < max(b) handled from b's side
            lo = (d & -d).bit_length() - 1  # smallest value in d
            keep_above = full_l ^ ((1 << (lo + 1)) - 1)  # values > lo
            for b in less_l[i]:
                bd = dom[b]
                nb = bd & keep_above
                if nb != bd:
                    if nb == 0:
                        return False
                    dom[b] = nb
                    if not inq[b]:
                        inq[b] = 1
                        queue.append(b)
            # a < i  =>  a < max(i)
            hi = d.bit_length() - 1  # largest value in d
            keep_below = (1 << hi) - 2  # values 1..hi-1
            for a in greater_l[i]:
                ad = dom[a]
                na = ad & keep_below
                if na != ad:
                    if na == 0:
                        return False
                    dom[a] = na
                    if not inq[a]:
                        inq[a] = 1
                        queue.append(a)
        return True

    cell_range = range(cells)

    def search(dom):
        # pick unfilled cell with fewest candidates (MRV)
        best = -1
        best_cnt = n + 1
        for i in cell_range:
            d = dom[i]
            if d & (d - 1):
                cnt = d.bit_count()
                if cnt < best_cnt:
                    best_cnt = cnt
                    best = i
                    if cnt == 2:
                        break
        if best < 0:
            return dom
        d = dom[best]
        while d:
            bit = d & -d
            d ^= bit
            nd = dom[:]
            nd[best] = bit
            if propagate(nd, [best]):
                got = search(nd)
                if got is not None:
                    return got
        return None

    if not propagate(dom, list(range(cells))):
        return None
    solved = search(dom)
    return [solved[i].bit_length() - 1 for i in range(cells)]


def main():
    try:
        names = [x for x in os.listdir("/input") if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out_path = "/output/" + name[:-3] + ".out"
    else:
        data = sys.stdin.buffer.read()
        out_path = None

    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        grid = nums[pos:pos + n * n]
        pos += n * n
        cons = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            cons.append((r1 * n + c1, r2 * n + c2))
        sol = solve_one(n, grid, cons)
        for r in range(n):
            out_lines.append(" ".join(map(str, sol[r * n:(r + 1) * n])))
    text = "\n".join(out_lines) + "\n"
    if out_path:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
