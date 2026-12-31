# Installation

This page describes how to install slapshot. It requires Python 3.11 or newer.

To add slapshot to your project with [uv](https://docs.astral.sh/uv/), run:

```
uv add slapshot
```

You can also install it with pip:

```
pip install slapshot
```

To verify the installation, print the version:

```python
import slapshot

print(slapshot.__version__)
```

## Development

To run the tests, clone the repository and install the development dependencies:

```
git clone https://github.com/braycarlson/slapshot
cd slapshot
uv sync
uv run python -m pytest
```

The tests that send requests to the NHL are skipped by default. You can run them with `uv run python -m pytest -m network`.
