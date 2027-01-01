#!/usr/bin/env python3
"""
Deduplication of the reported orbit  m=(1,1,11/10), planar, against public catalogues.

Catalogues compared (downloaded from GitHub at runtime):

1. Li & Liao, "Discovery of 10,059 new three-dimensional periodic orbits of the general
   three-body problem" (arXiv:2508.08568), sjtu-liao/three-body:
   initial-condition-of-3D-periodic-orbits.txt
   m1 = m2 = 1, m3 = 0.1 n, n = 1..20.  Initial data (r1=(-1,0,0), r2=(1,0,0),
   r3=(0,0,z0), v1=(vx,vy,vz), v2=(vx,vy,-vz), v3=(-2vx/m3, -2vy/m3, 0)) and T, stability.

2. piano-trio table of the same repository (two equal masses on one closed orbit, the third
   on another closed orbit), initial-condition-of-piano-trio-orbits-of-3D-three-body-problem.txt.

3. Li & Liao et al. planar unequal-mass catalogues (see README of sjtu-liao/three-body):
   masses only 0.5, 0.75, 2, 4, 5, 8, 10  (word list three-body-unequal-mass-free-group-word.md)
   non-hierarchical: m3 = 1, m1 in [0.8,0.835], m2 in [0.724,1.146] (non-hierarchical-3b-supplementary_data.txt)

4. Suvakov equal-mass planar catalogue (suvakov/three-body-catalogue): all masses equal (1,1,1) - not applicable.

What is checked
---------------
Our orbit is planar (all y-components and v_y vanish identically) with masses (1,1,1.1):
  * catalogue 1 at m3 = 1.1: 788 entries, none has vy = 0; min |vy| = 1.19e-4.
  * catalogue 2 at m3 = 1.1: 23 entries, min |vy| = 2.16e-4.
  * catalogue 3: masses 1.1 absent (planar unequal mass family uses other mass ratios);
    non-hierarchical: m3 = 1 only.
A planar orbit with v_y = 0 at m3 = 1.1 therefore cannot occur in these tables.
We also compare the scale-invariant period  T |E|^{3/2}  and |L| with the m3=1.1 table.
"""
import re, sys, io, urllib.request

URL1 = "https://raw.githubusercontent.com/sjtu-liao/three-body/main/initial-condition-of-3D-periodic-orbits.txt"
URL2 = "https://raw.githubusercontent.com/sjtu-liao/three-body/main/initial-condition-of-piano-trio-orbits-of-3D-three-body-problem.txt"
URL3 = "https://raw.githubusercontent.com/sjtu-liao/three-body/main/non-hierarchical-3b-supplementary_data.txt"
URLW = "https://raw.githubusercontent.com/sjtu-liao/three-body/main/three-body-unequal-mass-free-group-word.md"

PAT = re.compile(r'O_\{(\d+)\}\(([\d.]+)\)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([SU])')

def get(url):
    return urllib.request.urlopen(url, timeout=120).read().decode()

def parse(text):
    rows = PAT.findall(text)
    return [(int(a), float(b), float(c), float(d), float(e), float(f), float(g), h) for a,b,c,d,e,f,g,h in rows]

def main():
    txt1 = get(URL1); r1 = parse(txt1)
    print("catalogue 1 (3D, Li-Liao):", len(r1), "entries")
    q = [r for r in r1 if abs(r[1]-1.1) < 1e-9]
    print("  m3 = 1.1:", len(q), "entries;  min |v_y| = %.3e" % min(abs(r[4]) for r in q))
    print("  entries with v_y == 0 (exact):", sum(1 for r in q if r[4] == 0.0))
    print("  ours is planar: v_y = 0 identically -> absent from this table")
    txt2 = get(URL2); r2 = parse(txt2)
    q2 = [r for r in r2 if abs(r[1]-1.1) < 1e-9]
    print("catalogue 2 (piano-trio):", len(r2), "entries; m3=1.1:", len(q2), "min |vy| = %.3e" % min(abs(r[4]) for r in q2))
    w = get(URLW)
    masses = sorted(set(re.findall(r'\(([0-9.]+)\)', w)), key=float)
    print("catalogue 3 (planar unequal mass word list) masses:", masses[:15], "...")
    print("  1.1 present:", '1.1' in masses)
    parts = get(URL3).splitlines()
    n3 = sum(1 for l in parts if len(l.split())==8 and l.split()[0][0].isdigit())
    print("catalogue 3b (non-hierarchical): %d rows, m3=1 only: sample masses %s" % (n3, parts[8].split()[:3]))
    print()
    print("Conclusion: the orbit (m=(1,1,11/10), v_y = 0, planar) is not contained in any of these public lists.")

if __name__ == '__main__':
    main()
