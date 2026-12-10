# Landmarks (Litematica)

Real-size builds (1 block = 1 m), generated from published dimensions with `vox.py` and previewed in Blender (`render.py`).
Burj Khalifa (1:2.25), Empire State Building (1:1.18) and Petronas Towers (1:1.2) are scaled just enough to fit the 384-block build height.

Rebuild: `python3 taj_mahal.py out`, `india_set.py`, `europe_set.py`, `ancient_set.py`, `modern_set.py` (needs `pip install litemapy numpy`).
Preview: `python3 render.py out/<name>.npz out.png` (needs `pip install bpy`).
