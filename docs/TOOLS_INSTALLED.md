# Tools installed (log)
- 2026-11-25: owner approved installing project tooling.
  - `pip install praat-parselmouth==0.4.5`: FAILED (no wheel for Python 3.14.6; source build failed). Nothing installed.
  - `pip install --only-binary=:all: praat-parselmouth==0.4.6`: no matching distribution for this Python.
  - `pip install --only-binary=:all: pyworld`: no matching distribution for this Python.
  - Nothing was installed. Pitch flattening needs a Python 3.11-3.13 environment (or a C++ build toolchain). Not installed: installing another Python or a compiler is a bigger system change than the owner's approval covered, so I stopped and am asking.
  - Available and used: ffmpeg (atempo, rubberband), librosa pyin for measurement.
