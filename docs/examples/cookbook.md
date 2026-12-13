# Cookbook

Run the snippets in order in a Python session after [installation](../guides/installation.md). Include the CAD dependencies for build123d.

## Convert a drawing dimension before modelling

A drawing specifies a two-inch length. Check the conversion before mixing it with millimetre dimensions.

```python
from math import isclose

from common_models import Box, Cylinder, Difference
from common_models import units as u
from common_models.backends import Build123dBackend

length = (2 * u.inch).to(u.mm)
assert isclose(length.magnitude, 50.8)
plate = Box(length=length, width=24 * u.mm, height=8 * u.mm, id="plate")
```

For drawings with one default unit, see [Mixed units](mixed-units.md).

## Check that a through-hole removed the expected volume

Use a centred cutter longer than the thickness. Compare the evaluated volume in cubic millimetres with the analytical result.

```python
from math import pi

hole = Cylinder(radius=4, height=12, units=u.mm, id="cutter")
part = Difference(plate, hole, id="drilled")
result = Build123dBackend().evaluate(part)
expected = (50.8 * 24 - pi * 4**2) * 8
assert isclose(result.native.volume, expected, rel_tol=1e-8)
```

For off-centre cuts, see the [two-hole bracket](build123d-bracket.md).

## Report a rejected dimension

Catch the geometry error at the point where the input enters the recipe. Include the part identifier so a user can find the offending dimension.

```python
from common_models.exceptions import InvalidGeometryError

try:
    Box(length=-1, width=24, height=8, units=u.mm, id="cover")
except InvalidGeometryError as error:
    print(f"Check cover dimensions — {error}")
```

See [Validation and capability errors](validation-errors.md) for backend failures.
