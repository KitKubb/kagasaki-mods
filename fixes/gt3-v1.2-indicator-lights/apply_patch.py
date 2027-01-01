"""GT3 v1.2 indicator light fix.
Usage: python apply_patch.py <gt3-mod.dat> <new-output.dat>
Reads your original gt3-mod.dat (never modified) and writes a fixed copy.
indicator-fix.json holds only byte differences, no game files or model data."""
import sys, os, json, struct, zlib, hashlib, base64
sha = lambda d: hashlib.sha256(d).hexdigest()
if len(sys.argv) != 3: raise SystemExit(__doc__)
src, dst = sys.argv[1:]
if os.path.exists(dst): raise SystemExit('Output file already exists: ' + dst)
fix = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'indicator-fix.json')))
data = open(src, 'rb').read()
if sha(data) != fix['source_sha256']: raise SystemExit('This is not the GT3 v1.2 gt3-mod.dat this patch was made for.')
out = bytearray(data); o = 12
for i in range(struct.unpack_from('<i', data, 8)[0]):
    size = struct.unpack_from('<i', data, o + 8)[0]
    p = fix['blocks'].get(str(i))
    if p:
        raw = bytearray(zlib.decompressobj().decompress(data[o + 76:o + 76 + size]))
        d = zlib.decompress(base64.b64decode(p['delta'])); pos = q = 0
        while q < len(d):
            skip, n = struct.unpack_from('<IH', d, q); q += 6; pos += skip
            for b in d[q:q + n]: raw[pos] = (raw[pos] + b) & 255; pos += 1
            q += n
        if sha(raw) != p['result_sha256']: raise SystemExit('Block %d: result check failed' % i)
        z = zlib.compress(bytes(raw), 9)
        if len(z) > size: raise SystemExit('Block %d does not fit' % i)
        block = z + bytes(size - len(z))
        out[o + 76:o + 76 + size] = block
        out[o + 44:o + 76] = hashlib.sha256(block).digest()
        print('Block', i, 'patched')
    o += 76 + size
open(dst, 'wb').write(out)
print('Done:', dst)
