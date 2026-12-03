x0, x1 = 0.1196, 0.1204
y0, y1 = 0.0000, 0.0650
z0, z1 = 0.0400, 0.0600
nx, ny, nz = 4, 26, 10

lines = []
for iy in range(ny + 1):
    y = y0 + (y1 - y0) * iy / ny
    for iz in range(nz + 1):
        z = z0 + (z1 - z0) * iz / nz
        for ix in range(nx + 1):
            x = x0 + (x1 - x0) * ix / nx
            nid = 1 + ix + (nx + 1) * (iz + (nz + 1) * iy)
            lines.append(f"{nid:6d}, {x:.8f}, {y:.8f}, {z:.8f}")
with open("_nodes.inc", "w") as f:
    f.write("\n".join(lines) + "\n")

el_lines = []
eid = 1
for iy in range(ny):
    for iz in range(nz):
        for ix in range(nx):
            def n(dx, dy, dz):
                return 1 + (ix + dx) + (nx + 1) * ((iz + dz) + (nz + 1) * (iy + dy))
            n1 = n(0, 0, 0)
            n2 = n(1, 0, 0)
            n3 = n(1, 1, 0)
            n4 = n(0, 1, 0)
            n5 = n(0, 0, 1)
            n6 = n(1, 0, 1)
            n7 = n(1, 1, 1)
            n8 = n(0, 1, 1)
            el_lines.append(
                f"{eid:6d}, {n1:6d}, {n2:6d}, {n3:6d}, {n4:6d}, "
                f"{n5:6d}, {n6:6d}, {n7:6d}, {n8:6d}"
            )
            eid += 1
with open("_elems.inc", "w") as f:
    f.write("\n".join(el_lines) + "\n")

root_ids = [1 + ix + (nx + 1) * iz for iz in range(nz + 1) for ix in range(nx + 1)]
tip_ids = [1 + ix + (nx + 1) * (iz + (nz + 1) * ny) for iz in range(nz + 1) for ix in range(nx + 1)]
wet_ids = []
for iy in range(1, ny + 1):
    for iz in range(nz + 1):
        for ix in range(nx + 1):
            on_face = (ix in (0, nx)) or (iz in (0, nz)) or (iy == ny)
            if on_face:
                wet_ids.append(1 + ix + (nx + 1) * (iz + (nz + 1) * iy))

def write_set(fname, ids):
    with open(fname, "w") as f:
        for i in range(0, len(ids), 16):
            f.write(", ".join(str(k) for k in ids[i:i+16]) + "\n")

write_set("_nroot.inc", root_ids)
write_set("_ntip.inc", tip_ids)
write_set("_wet.inc", wet_ids)
print(f"Generated: {len(lines)} nodes, {eid - 1} elements, {len(wet_ids)} WET nodes")
