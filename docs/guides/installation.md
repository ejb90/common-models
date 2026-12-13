# Installation

## Core package and CAD engine

The core installation provides portable recipes without a CAD kernel:

```bash
uv sync
```

Install `common-models[cad]` (or run `uv sync --extra cad`) to evaluate recipes with build123d and its OpenCASCADE bindings. Install `common-models[chemistry]` (or run `uv sync --extra chemistry`) to expand chemical compositions.

The portable recipe model never stores native handles, but a normal installation can still
evaluate recipes without requiring another package-selection step.

## Browser viewer

The editor-independent viewer is an optional integration:

```bash
uv sync --extra cad --extra view
uv run ocp-viewer
```

Open the address printed by `ocp-viewer`, normally <http://127.0.0.1:3939/>.

## VS Code viewer

The VS Code integration has two parts:

1. Install the **OCP CAD Viewer** extension from the VS Code Marketplace.
2. Install its Python transport in this environment:

```bash
uv sync --extra cad --extra vscode
```

The `vscode` extra cannot install the editor extension itself. It only provides the
`ocp_vscode` Python package used to send evaluated objects to the extension.

Follow [Set up VS Code for visualisation](vscode-visualisation.md) to select the project
interpreter, start the viewer, check the connection, and troubleshoot common problems.

## Meshing

Install Gmsh and meshio support separately:

```bash
uv sync --extra mesh
```
