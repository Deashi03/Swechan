"""Etapp 10: builder for Vardag 3 in Vardagssvenska (see tools/production/kurs2/k2.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'kurs2'))
from k2 import Course, ch, tf, fix, D, TODAY  # noqa: F401,E402
C = Course('vardag3')
UNITS = C.UNITS
unit = C.unit
v3 = C.build
