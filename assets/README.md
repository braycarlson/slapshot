# slapshot brand assets

The wordmark is Anton, lowercase, skewed -12deg, with tracking at -0.015em and a two-step
motion trail behind it.

## Files

Every SVG has its type converted to outlines, so no font has to be installed and the
artwork scales to any size. Each one is cropped to the outline bounds plus a 7% optical
margin, so it drops into a layout without stray offsets and without clipping.

| File | What it is |
|---|---|
| `slapshot-wordmark-on-light.svg` | The primary wordmark with its trail, transparent, for light surfaces. |
| `slapshot-wordmark-on-dark.svg` | The same wordmark in ice, transparent, for dark surfaces. |
| `slapshot-wordmark-mono-on-light.svg` | The single-colour graphite wordmark, no trail, for small sizes. |
| `slapshot-wordmark-mono-on-dark.svg` | The single-colour ice wordmark, no trail, for small sizes. |
| `slapshot-mark-on-light.svg` | The "s" alone, transparent, for light surfaces. |
| `slapshot-icon-on-dark.svg` | The square avatar tile at 512x512, on graphite. |
| `slapshot-icon-on-light.svg` | The same tile on ice. |
| `slapshot-banner-on-dark.svg` | The 1280x640 README and social banner, wordmark centred on graphite. |
| `slapshot-banner-on-light.svg` | The same banner on ice. |

Every wordmark and banner above also ships as a PNG under the same name, rasterized from
the same SVG. The mark and the ice tile ship one raster each at 512, and the graphite tile
ships a ladder from `slapshot-icon-on-dark-32.png` to `slapshot-icon-on-dark-512.png`,
which is the set to use as a favicon.

The transparent files carry a viewBox trimmed to the ink bounds. Add clear space with
padding rather than expecting it inside the file.

## Colours

| Name | Value |
|---|---|
| graphite | `#1a2026` |
| ice | `#e7ecf0` |
| on-dark | `#eef2f5` |
| trail light | `#d0d5d9` |
| trail dark | `#a5acb1` |

## Usage

A mono file is the one to use below 200px of wordmark width, over photography, or anywhere
a single ink is required. The tile replaces the wordmark where the space is square.
