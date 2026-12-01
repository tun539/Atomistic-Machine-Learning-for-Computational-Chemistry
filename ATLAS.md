# Atomistic ML Atlas

This fork extends [Xiao Jin's catalogue](https://github.com/Eipgen/Atomistic-Machine-Learning-for-Computational-Chemistry) with an offline model finder, traceable shortlists and an automated refresh. Upstream history, releases' Git tags, comparison notes and the original MIT notice are preserved. Listed third-party projects distribute their code and weights under their own terms.

[Open model finder](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/) · [Download complete catalogue JSON](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/catalog.json) · [Download CSV](https://tun539.github.io/Atomistic-Machine-Learning-for-Computational-Chemistry/catalog.csv)

## From question to shortlist

1. Enter a method or scientific keyword such as `equivariant`. Filter the method family to **Force Field Method** and the primary source to **Code repository**.
2. Click **Shortlist** on relevant implementations. **Compare shortlist** puts their methods, concepts and primary links side by side. **Catalogue evidence** opens the exact source line at the build commit.
3. Export the shortlist as JSON. It contains the build revision, source checksum and every contributing listing. The browser stores selected IDs on the device when local storage is available. The application sends no search or selection data to a backend.
4. Verify supported elements, checkpoint license, units, hardware needs and validation domain in the primary project. For an end-to-end energy-label example, see [Vibronic Bench](https://github.com/tun539/vibronic-bench).

## Offline and batch use

Clone the fork or unzip its source, then run the following from the repository root with Python 3.10+. Search and build use the Python standard library.

```sh
python -m atlas check
python -m atlas search "equivariant" --category "Force Field Method" --tag forces
python -m atlas search "QM/MM" --format csv > qmmm.csv
python -m atlas search "electron density" --format json > density.json
python -m atlas build
```

Double-click **build/index.html**. The HTML embeds the full dataset and works offline. The same build produces **catalog.csv** and **catalog.json** for notebooks, spreadsheets and lab pipelines. To use an already-built file, download the **offline-atlas** artifact from a successful [Atlas build](https://github.com/tun539/Atomistic-Machine-Learning-for-Computational-Chemistry/actions/workflows/atlas.yml).

### Reading the index

A record identifies a combination of catalogue name and primary URL. Repeated listings with the same identity share one record and retain their headings, text and line numbers in `mentions`. Same-name implementations with different URLs stay separate. Search requires every query term and applies all selected filters. Results are sorted by name. Concept tags indicate words used in the descriptions. Primary-source type comes from the linked domain. A paper-only entry may describe a model with code available elsewhere.

`readme_sha256` fingerprints the input bytes. `revision` gives the Git commit for source links. For builds from an extracted ZIP without Git history, the value is `local` and source links fall back to main. Local uncommitted README edits are identified by the checksum; commit them before sharing line-level links.

## Automation

| Trigger | What happens | Human attention |
|---|---|---|
| Pull request | Parse every entry, run regression checks, compile the embedded JavaScript and produce a downloadable offline build | Review the proposed scientific descriptions |
| Push to main | Rebuild JSON, CSV, HTML and publish the tested catalogue to GitHub Pages | Investigate a failed check or deployment |
| Tuesday at 01:23 UTC (08:23 in Viet Nam), or **Run workflow** | Fetch upstream and merge eligible catalogue edits. If upstream is current, skip the merge, index rebuild and deployment. Publish only a changed revision. | Review conflicts, non-catalogue files or a failed validation |
| First Sunday of the month or manual link check | Run the inherited outbound-link checker independently of ordinary edits | Inspect the upstream site before treating a blocked request as a broken link |

The synchronization job accepts upstream edits limited to README.md, Markdown files under compareinfo and words-to-ignore.txt. It validates the merged tree before committing and uses a normal fast-forward-only push from its local merged commit. Concurrent edits cannot be overwritten. On failure the main branch and previously published site remain available. Review upstream changes in a separate branch, then rerun the workflow. To rebuild the current revision manually, uncheck **Check upstream before publishing** in the workflow form. When forking again, enable Actions and select **GitHub Actions** as the Pages source.

## Calculator preflight for a dry lab

The optional ASE experiment checks a single force component against central energy differences. It displaces one atom in a 32-atom periodic fcc copper cell, records three step sizes and checks agreement at 0.0001 Å to 10⁻⁵ eV/Å. Run it before adapting a simulation workflow to another calculator. It uses a classical reference potential. Results establish the sign and units for this test system.

```sh
python -m pip install -r examples/requirements.txt
python examples/force_audit.py --out atlas-audit.json
```

GitHub Actions also runs the experiment and attaches its JSON output, including elapsed time, software versions, energies and forces. [ASE EMT documentation](https://ase.gitlab.io/ase/ase/calculators/emt.html)

## Contribute and measure

Add a linked entry and its description in the relevant README section. Verify it with `python -m atlas check`, run `python -m unittest discover -s tests -v`, and build the finder. No generated catalogue files need a manual edit. The parser reports the source line if a model entry has an invalid link or missing description.

For a time study, give the same question and verification criteria to two groups. Time the path from task assignment to a three-model shortlist with primary URLs and source evidence, using the original catalogue and the finder. Record completion rate, errors, prior experience and median time. Build and search durations alone do not measure time saved by researchers.
