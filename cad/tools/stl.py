"""Binary STL reading, writing and checking; stdlib only, shared by FreeCAD and the CLI tools."""
import struct


def write(path, tris, name):
    with open(path, "wb") as f:
        f.write(name.encode()[:80].ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        for a, b, c in tris:
            u = [b[i] - a[i] for i in range(3)]
            v = [c[i] - a[i] for i in range(3)]
            n = [u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]]
            length = sum(x * x for x in n) ** .5 or 1
            f.write(struct.pack("<12fH", *[x / length for x in n], *a, *b, *c, 0))


def read(path):
    with open(path, "rb") as f:
        f.seek(80)
        n, = struct.unpack("<I", f.read(4))
        data = f.read(50 * n)
    return [[t[3:6], t[6:9], t[9:12]] for t in struct.iter_unpack("<12fH", data)]


def bad_edges(tris):
    """Edges not shared by exactly one face in each direction (open or non-manifold)."""
    edges = {}
    for t in tris:
        for i in range(3):
            e = (tuple(t[i]), tuple(t[(i + 1) % 3]))
            edges[e] = edges.get(e, 0) + 1
    return sum(1 for (a, b), n in edges.items() if n != 1 or edges.get((b, a), 0) != 1)


def report(tris):
    """Size, triangle count and bad edges of a mesh."""
    span = [(min(p[i] for t in tris for p in t), max(p[i] for t in tris for p in t))
            for i in range(3)]
    return {"size": [hi - lo for lo, hi in span], "tris": len(tris), "bad_edges": bad_edges(tris)}
