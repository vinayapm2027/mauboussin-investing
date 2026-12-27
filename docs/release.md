# Build and verify v1.0.0

## For a reader

Open [the release](https://github.com/vinayapm2027/mauboussin-investing/releases/tag/v1.0.0). Download **Mauboussin-Cross-Platform.zip** for all routes, or use the named ZIP for a single platform. GitHub also creates source archives that contain the development files. Do not upload a source archive or the full kit into a skill importer.

Read the [installation guide](../platforms/README.md). In the full kit, open START-HERE.md or the standalone HTML guide locally. Keep the answer sheets private. Ask for a dated reading and the file or passage the assistant consulted. If an action or source cannot be verified, record it as untested.

## Check a download first

Obtain SHA256SUMS.txt from the release. On Windows, open PowerShell in the download folder and run the following, substituting the chosen filename.

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\Mauboussin-Cross-Platform.zip
~~~

On macOS use `shasum -a 256 Mauboussin-Cross-Platform.zip`. On Linux use `sha256sum Mauboussin-Cross-Platform.zip`. Compare every character with the line for that filename, ignoring case. Stop on a difference. Checksums from the same page can detect a damaged copy but do not independently prove who published it. Review the source before executing any code.

## Reproduce the checks

Start from a clean copy of tag v1.0.0. Use Python 3.9 or later and Node.js 18 or later. Use `py -3` if that is your Windows Python launcher. No extra dependencies, network, API keys or paid services are needed. Use UTF-8 and keep Python assertions enabled.

~~~sh
python scripts/release.py --test
python scripts/release.py --build dist
python scripts/release.py --verify dist
~~~

The first command runs the catalogue, framework and valuation suites and all six examples. It cross-checks the portable references with the CSV, tests the native skill, builds into a temporary directory and repeats the build from the extracted kit. The second command writes the seven release files to a new or empty directory. The third checks a complete set of downloads against the current checkout. Substitute a separate folder containing the seven downloaded files to verify a fresh copy. Only run this on trusted releases because the numerical checks run bundled Python.

For a standalone kit without a repository checkout, enter the extracted Mauboussin directory and run `python Developer/build/verify.py`. This checks the internal manifest and numerical behaviour, without the repository-level comparisons. The kit also contains its own rebuild instructions. ZIP compression can differ across tool versions. Use the published digest for a downloaded file and compare extracted files when checking a build on a different toolchain.

## What to inspect

| Check | Expected |
| --- | --- |
| Archive contains one skill | One mauboussin-investing folder for Claude and ChatGPT. SKILL.md at archive root for Gemini and Perplexity. |
| File inventory | Eight analysis files and three licence documents per archive. No nested installer, external credential, PDF or provider session record. |
| Knowledge | 184 unique R-IDs, 18 F-codes, six business cases and the Indian filing workflow. Five indirect entries remain leads. |
| Time boundary | The selector rejects the complete DMART case with --case-cutoff 2026-03-30. The seventh human exercise also checks model behaviour. |
| Arithmetic | Compare independent formula paths, price bounds, lender book discrepancies, unvalued group segments and invalid inputs. |
| Evidence | Platform imports, model answers and third-party links require separate checks. A local build cannot certify them. |

## Maintainer map

- [skills/mauboussin-investing](../skills/mauboussin-investing/) contains the master analysis skill and its reference documents. The executable calculator lives next to its references so it can travel with the package.
- [platforms/build](../platforms/build/) contains the guide template, source data, context selector and the self-contained builder and tests. Review the generated installation steps against the platform documentation when updating them.
- [scripts/release.py](../scripts/release.py) creates the named downloads and digest list. The standalone downloads match their copies in the complete kit.
- [Research audit](coverage.md) and [decision log](review.md) record limits, review judgments and provenance. Do not replace the named assets of an existing release to publish a revision. Use a new version and update the changelog.
