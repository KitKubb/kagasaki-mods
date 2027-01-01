Porsche 911 GT3 (Comet S2) v1.2 - indicator light fix

PROBLEM
The indicators blink, but are barely visible in daylight. Causes found:
1. A white cover mesh sits on top of the indicator and reversing LEDs
   (block 83 mesh 21, block 92 meshes 35 and 42).
2. The front indicators, the left rear indicator and both reversing lights
   are behind a hazy glass material. The right rear one has clear glass and
   was about 2.5x stronger in the same scene.
   (block 83 mesh 11, block 92 meshes 15 and 24)
3. The rear indicator normals point upwards, so they reflect the sky.
4. The rear UVs are stretched, giving white streaks in the corner.

WHAT THE FIX CHANGES (blocks 83 and 92 only, all three detail levels)
- Collapses the white covers and hazy glass pieces listed above.
- Moves the front indicator LEDs about 5 mm forward.
- New UVs and normals for the front/rear indicators and reversing lights.
- One per-lamp vertex parameter on the rear indicators now matches the
  side indicators.
- The side indicators were already good and are unchanged.

HOW TO USE (Python 3, no extra packages)
  python apply_patch.py gt3-mod.dat gt3-mod-fixed.dat
Your original file is not modified. The script checks that it is v1.2,
checks the result, keeps every block at its original size and updates the
SHA-256 of each changed block. It does not touch the game itself.

TESTED IN GAME
Hazard lights front and rear by day (overcast) and night, reversing light,
brake light, headlights at night, left/right signal separately, view from
30-50 m, front indicators in direct sun.

The patch contains only byte differences, no game files or model files.
