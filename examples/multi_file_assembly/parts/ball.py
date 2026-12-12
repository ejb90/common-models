"""Define one reusable ball in its local coordinate system."""

from common_models import Sphere
from common_models import units as u

ball = Sphere(radius=4 * u.mm, id="part.ball")
