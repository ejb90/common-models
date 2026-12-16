<p align="center">
  <img src="docs/assets/logo.svg" width="72" height="72" alt="common-models logo">
</p>

# common-models

[![Checks](https://github.com/ejb90/common-models/actions/workflows/test.yml/badge.svg)](https://github.com/ejb90/common-models/actions/workflows/test.yml)
[![Documentation](https://github.com/ejb90/common-models/actions/workflows/pages.yml/badge.svg)](https://ejb90.github.io/common-models/)
[![License](https://img.shields.io/github/license/ejb90/common-models)](LICENSE.md)

common-models provides unit-aware geometry recipes, materials and assemblies. Its optional build123d backend evaluates supported operations using OpenCASCADE.

Part of the [Common Tools suite](https://ejb90.github.io/common-tools/).

## Quick start

From a checkout with [uv](https://docs.astral.sh/uv/) and Python 3.11–3.14 (below 3.15), install the CAD extra.

```sh
uv sync --locked --extra cad
```

Save this as `example.py` and run `uv run --locked --extra cad python example.py`.

```python
from common_models import Box, Cylinder, Difference, Translate, units as u
from common_models.backends import Build123dBackend

body = Box(length=40, width=24, height=8, units=u.mm, id="body")
hole = Cylinder(radius=4, height=12, units=u.mm, id="hole")
left = Translate(hole, (-12, 0, 0), units=u.mm, id="left-hole")
right = Translate(hole, (12, 0, 0), units=u.mm, id="right-hole")
bracket = Difference(body, left, right, id="bracket")
print(Build123dBackend().evaluate(bracket).native.volume)
```

## Documentation

[Read the documentation](https://ejb90.github.io/common-models/)

[Introduction](https://ejb90.github.io/common-models/introduction/) · [Examples](https://ejb90.github.io/common-models/examples/) · [API](https://ejb90.github.io/common-models/reference/)

## Development

Run the documentation build and checks from the repository root.

```sh
uv run --locked --extra docs --extra cad --extra chemistry mkdocs build --strict
uv run --locked --extra dev --extra cad --extra chemistry pytest
```

## Contributing

See the [contributing guide](https://github.com/ejb90/common-tools/blob/main/CONTRIBUTING.md).

## Licence

[MIT licence](LICENSE.md).
