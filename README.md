<p align="center">
    <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/slapshot-wordmark-on-dark.svg">
        <source media="(prefers-color-scheme: light)" srcset="assets/slapshot-wordmark-on-light.svg">
        <img alt="slapshot" src="assets/slapshot-wordmark-on-light.svg" width="500">
    </picture>
</p>

<p align="center">
    <em>A synchronous and asynchronous client for the unofficial NHL API.</em>
</p>

<p align="center">
    <a href="https://www.python.org"><img alt="python" src="https://img.shields.io/badge/python-3.11+-blue.svg?style=flat-square"></a>
    <a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square"></a>
</p>

<p align="center">
    <a href="docs/index.md"><strong>Documentation</strong></a>
    &middot;
    <a href="docs/setup/quickstart.md"><strong>Quickstart</strong></a>
</p>

<br>

slapshot provides one typed interface for the four services of the NHL API. The API is undocumented, and each service has its own paths, parameters and response formats. Responses with a stable format are decoded into structs, and the others are returned as decoded JSON. The synchronous and asynchronous clients have the same methods.
