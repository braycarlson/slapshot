set shell := ["sh", "-c"]
set windows-shell := ["powershell.exe", "-c"]

[doc('Type-check the package')]
check:
    uv run ty check slapshot

[doc('Run the continuous integration pipeline')]
ci:
    uv run ruff format --check .
    uv run ruff check .
    uv run ty check slapshot
    uv run pytest

[doc('Build the documentation site and fail on a broken link')]
docs:
    uv run --only-group docs zensical build --strict

[doc('Serve the documentation site with live reload')]
docs-run:
    uv run --only-group docs zensical serve

[doc('Format every Python file')]
fmt:
    uv run ruff format .

[doc('Lint the examples, the package, and the tests with tigerstyle-lsp and ruff, and check the format')]
lint:
    tigerstyle-lsp check examples slapshot tests --format concise
    uv run ruff check .
    uv run ruff format --check .

[default]
[doc('List every recipe')]
list:
    @just --list

[doc('Run the test suite: just test [pytest arguments]')]
test *arguments:
    uv run pytest {{ arguments }}

[doc('Run the tests that call the NHL API')]
test-network:
    uv run pytest -m network
