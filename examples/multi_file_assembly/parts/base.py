"""Define a base independently of any assembly placement."""

from common_models import Box
from common_models import units as u

base = Box(length=50, width=24, height=4, units=u.mm, id="part.base")
