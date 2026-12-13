"""Etapp 10: builder for Fördjupning in Universitetsord (see tools/production/kurs2/k2.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'kurs2'))
from k2 import Course, ch, tf, fix, D, TODAY  # noqa: F401,E402
C = Course('fordjupning')
UNITS = C.UNITS
unit = C.unit
fd = C.build
