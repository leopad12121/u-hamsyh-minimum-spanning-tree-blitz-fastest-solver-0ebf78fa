import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        w = nums[4::3]
        u = nums[2::3]
        v = nums[3::3]
        # Sort edge indices by weight only: comparing plain ints beats
        # building and comparing (w, u, v) tuples.
        order = sorted(range(m), key=w.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            ru = u[i]
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v[i]
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w[i]
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    out = "/output/" + name[:-3] + ".out"
    try:
        with open(out, "w") as f:
            f.write(str(answer) + "\n")
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w") as f:
            f.write(str(answer) + "\n")


main()
