#!/usr/bin/env python3
"""Render the previews: R8 with Blender to ../renders/r8, legacy R5 with OpenSCAD to ../renders/r5.

   python3 cad/tools/render.py              # every R8 view
   python3 cad/tools/render.py deck         # only images whose name contains one of the arguments
   python3 cad/tools/render.py r5           # the R5 views (needs openscad)
   python3 cad/tools/render.py --list       # the names, nothing rendered

The part views read the exported STLs, so run export.py first; the assembly views build their own
meshes in FreeCAD. The hand crank generator is a separate project
(github.com/jsoeterbroek/handcrank); its previews are rendered by its own cad/tools/render.py."""
import subprocess, sys, os, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); CAD = os.path.dirname(HERE); ROOT = os.path.dirname(CAD)
OUT_R5 = os.path.join(ROOT, 'renders', 'r5')
STL_R5 = os.path.join(ROOT, 'stl', 'r5')
OUT_R8 = os.path.join(ROOT, 'renders', 'r8')
STL_R8 = os.path.join(ROOT, 'stl', 'r8')
ISO = '0,0,0,55,0,25,0'    # gimbal camera rotation used with --viewall

sys.path[:0] = [HERE, CAD]
import blender_run  # noqa: E402
import freecad_run  # noqa: E402
from r8 import scene  # noqa: E402

# ---------------------------------------------------------------- R8, Blender
R8_PARTS = ['r8_tray', 'r8_deck', 'r8_deck_lower', 'r8_deck_upper', 'r8_lid_plate',
            'r8_deck_td2_5in', 'r8_deck_td2_5in_lower', 'r8_deck_td2_5in_upper',
            'r8_deck_waveshare_7in']
# name: (assembly() arguments, camera tilt, camera turn)
R8_ASSEMBLIES = {'r8_assembly': ({'lid': 100}, 55, 205),
                 'r8_cassette': ({'without_lid': True}, 50, 205),
                 'r8_exploded': ({'without_lid': True, 'explode': 1}, 62, 205)}
R8_VIEWS = [f'ktemata_{p}' for p in R8_PARTS] + list(R8_ASSEMBLIES)
R8_BG = '#ffffff'


def render_r8(names):
    os.makedirs(OUT_R8, exist_ok=True)
    out = lambda n: [os.path.join(OUT_R8, n + '.png')]  # noqa: E731
    shots = []
    for name in names:
        if name in R8_ASSEMBLIES:
            continue
        stl = os.path.join(STL_R8, name + '.stl')
        if not os.path.exists(stl):
            sys.exit(f'{name}: missing STL, run export.py first')
        shots.append({'size': (1200, 950), 'camera': {'tilt': 55, 'turn': 25}, 'background': R8_BG,
                      'frames': out(name),
                      'objects': [{'stl': stl, 'color': '#d9a441', 'matrices': [scene.move(0, 0, 0)]}]})
    with tempfile.TemporaryDirectory() as td:
        wanted = [n for n in names if n in R8_ASSEMBLIES]
        meshes = {p: os.path.join(td, p + '.stl') for p in scene.COLORS}
        if wanted:
            freecad_run.build([{'part': p, 'stl': path} for p, path in meshes.items()])
        for name in wanted:
            pose, tilt, turn = R8_ASSEMBLIES[name]
            pose = dict(pose)
            skip = {'r8_lid_plate', 'k06'} if pose.pop('without_lid', False) else set()
            shots.append({'size': (1400, 1100), 'camera': {'tilt': tilt, 'turn': turn},
                          'background': R8_BG, 'frames': out(name),
                          'objects': [{'stl': meshes[p], 'color': scene.COLORS[p], 'matrices': [m]}
                                      for p, m in scene.assembly(**pose).items() if p not in skip]})
        blender_run.render(shots)
    for name in names:
        print(f'ok   {name}.png')


# ---------------------------------------------------------------- R5, OpenSCAD
# name: (source, size, camera, extra args, full CGAL render?)
#   source = .scad file in cad/, or 'stl:<part>' for an exported STL (print orientation)
VIEWS = {
    'ktemata_r5_tray':          ('stl:r5_tray',      (1200, 950), ISO, [], True),
    'ktemata_r5_deck':          ('stl:r5_deck',      (1200, 950), ISO, [], True),
    'ktemata_r5_lid_plate':     ('stl:r5_lid_plate', (1200, 950), ISO, [], True),
    'ktemata_r5_lid_cover':     ('stl:r5_lid_cover', (1200, 950), ISO, [], True),
    'ktemata_r5_lid_cover_test_dimensions': ('stl:r5_lid_cover_test_dimensions', (1200, 950), ISO, [], True),
    'ktemata_r5_lid_cover_waveshare_7in': ('stl:r5_lid_cover_waveshare_7in', (1200, 950), ISO, [], True),
    'r5_assembly':  ('assembly_r5.scad', (1400, 1100), ISO, [], True),
    'r5_cassette':  ('assembly_r5.scad', (1400, 1100), ISO, ['-D', 'SHOW_HOST=false'], True),
    'r5_exploded':  ('assembly_r5.scad', (1400, 1100), '0,0,0,60,0,30,0',
                     ['-D', 'SHOW_HOST=false', '-D', 'EXPLODE=60'], True),
    # dark view for site/ (same geometry, Tomorrow Night instead of Tomorrow); build.sh copies it
    'site_r5_exploded': ('assembly_r5.scad', (1400, 1000), '0,0,0,60,0,30,0',
                         ['-D', 'SHOW_HOST=false', '-D', 'EXPLODE=60'], True),
}

# The site is dark; the default Tomorrow scheme renders on white and clashes with it.
DARK = {'site_r5_exploded'}


def render(name, td):
    src, (w, h), cam, extra, full = VIEWS[name]
    if src.startswith('stl:'):
        stl = os.path.join(STL_R5, "ktemata_" + src[4:] + ".stl")
        if not os.path.exists(stl):
            return name, 1, ['missing STL: run export.py first']
        src = os.path.join(td, name + '.scad')
        open(src, 'w').write(f'color("#4a72b0") import("{stl}");\n')
    else:
        src = os.path.join(CAD, src)
    view = ['--camera=' + cam] + (['--viewall', '--autocenter'] if cam.startswith('0,0,0,') else [])
    scheme = 'Tomorrow Night' if name in DARK else 'Tomorrow'
    cmd = ['openscad', '-o', os.path.join(OUT_R5, name + '.png'), f'--imgsize={w},{h}',
           f'--colorscheme={scheme}', *(['--render'] if full else []), *view, *extra, src]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return name, r.returncode, r.stderr.strip().splitlines()[-1:] if r.returncode else ''


if '--list' in sys.argv[1:]:
    print('\n'.join(R8_VIEWS + list(VIEWS))); sys.exit(0)

args = sys.argv[1:]
names = [n for n in R8_VIEWS + list(VIEWS) if any(a in n for a in args)] if args else R8_VIEWS
if not names:
    sys.exit(f'no view matches {args}')
if r8 := [n for n in names if n in R8_VIEWS]:
    render_r8(r8)
if r5 := [n for n in names if n in VIEWS]:
    os.makedirs(OUT_R5, exist_ok=True)
    with tempfile.TemporaryDirectory() as td, ThreadPoolExecutor(os.cpu_count() or 4) as ex:
        for name, rc, err in ex.map(lambda n: render(n, td), r5):
            print(f'{"ok  " if rc == 0 else "FAIL"} {name}.png {err or ""}')
            if rc:
                sys.exit(1)
