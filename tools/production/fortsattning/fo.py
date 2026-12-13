"""Etapp 10: builder for Fortsättning in Universitetsord (see tools/production/kurs2/k2.py)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'kurs2'))
from k2 import Course, ch, tf, fix, D, TODAY  # noqa: F401,E402
C = Course('fortsattning')
UNITS = C.UNITS
unit = C.unit
fo = C.build
