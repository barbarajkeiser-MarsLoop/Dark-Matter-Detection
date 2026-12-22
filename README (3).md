<p align="center"><img src="images/fig0_evidence_tiers.png" alt="Evidence tiers used in this repo: Verified, Supported with limits, Speculation, Coincidence risk" width="720"></p>

# 🌌 Dark Matter Detection

> **A toolkit for finding invisible forces in code, and a set of open questions about whether the same idea reaches further.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/) [![Status: Alpha](https://img.shields.io/badge/status-alpha-orange.svg)](#known-issues)

Open to consulting/collaboration. DM [@KJ_Barbara](https://x.com/KJ_Barbara) or email barbara.j.keiser@gmail.com.

---

> File links below use the names produced by [`rename_files.sh`](rename_files.sh). Run it first, or the links to the extensionless files will not resolve.

## How to read this repo

Everything here is labeled with one of four tiers. The labels are about **evidence**, not about how interesting or how likely something feels.

| Tier | Meaning |
|---|---|
| ✅ **Verified** | Re-run from a clean clone and reproduced exactly. |
| 🟡 **Supported, with limits** | The result holds, but is narrower than the claim attached to it. The limit is stated. |
| 🟠 **Speculation** | An interpretation or hypothesis. Nothing in this repo tests it. |
| 🔴 **Coincidence risk** | A pattern that could arise by chance or by how the input was built. Treat as a lead, not a finding. |

Audit last done **Dec 21, 2026** (Barbara J. Keiser + Claude): every Python file was run, the null-case test was reproduced exactly, and the dolphin data was checked against the published source.

---

## ✅ Verified: the null-case numbers · 🟡 the detectors run, with measured limits

Four static analyzers built on Python's `ast` module. Each flags one pattern. **They all run and flag exactly what their rules say. How often those flags are worth a human's attention is a separate question, and it was measured on 500 stdlib files (267k lines) on Dec 22, 2026.**

| Detector | Looks for | File | Stdlib findings | Precision observed |
|---|---|---|---|---|
| Magic Gravity | Unexplained numeric constants | [`magic_gravity.py`](magic_gravity.py) | 257 kept (417 total) | 6/100 clear, 18/100 counting borderline (one rater) |
| Zombie Orbits | Calls whose result is discarded, functions with no return, empty loops | [`zombie_orbits.py`](zombie_orbits.py) | 11,020 | **0/38 sampled** |
| Evidence Voids | Exceptions caught without logging | [`evidence_voids.py`](evidence_voids.py) | 3,227 | **0/20 sampled** (1 borderline) |
| Phantom Loops | `while True` loops that exit on the first pass | [`phantom_loops.py`](phantom_loops.py) | 0 | n/a (no hits); 3 of 5 seeded cases caught, 0 of 3 normal loops wrongly flagged |

Run everything together with [`dark_matter_scanner.py`](dark_matter_scanner.py). Usage notes: [`DETECTORS_USAGE.md`](DETECTORS_USAGE.md). Pattern write-ups: [`zombie_orbit_pattern.md`](zombie_orbit_pattern.md), [`MANIFESTO.md`](MANIFESTO.md).

**Why Zombie Orbits and Evidence Voids score near zero.** In the sample, 79% of Zombie findings are `DISCARDED_CALL`, which flags *any* statement that is a bare call. That is how every mutating or side-effecting call is written (`items.sort()`, `sock.listen()`, `cache.clear()`). `NO_RETURN_FUNCTION` flags constructors, abstract methods and setters. The four `EMPTY_LOOP` hits are deliberate drain loops (`while f.read(n): pass`). Evidence Voids flags routine idioms: optional-import fallbacks (`except ImportError: pass`), best-effort cleanup, and errors that are re-raised or converted. Treat their scores as unvalidated, not as quality signals, until the rules are narrowed.

**Limits of this check.** Labels are one rater (Claude), on the stdlib. Zero hits in 20 to 38 samples puts the true precision at roughly 15% or lower (95% upper bound), not at exactly zero. Phantom Loops misses `while 1: break` and a loop that does work and then breaks unconditionally.

---

## 🟡 Supported, with limits: the resonance score and the null-case test

The Universal Resonance Tool scores each node as `0.4 × degree + 0.4 × local clustering + 0.2 × betweenness`. The null-case test asks whether that score separates a real social network from random wiring.

- Script: [`null_case_validation.py`](null_case_validation.py) · Output: [`null_case_results.txt`](null_case_results.txt)
- **Reproduced exactly:** real network 0.198783, random average 0.054662, 18.25σ, 0 of 100 random graphs beat it.

<p align="center"><img src="images/fig1_null_case.png" alt="Histogram: random and degree-preserving graphs score near 0.05; Watts-Strogatz small-world graphs score near 0.19, overlapping the dolphin edge list at 0.199" width="720"></p>

**What this shows.** The score separates a *clustered* network from an *unclustered* one. It also survives a stricter null that keeps every node's degree ([`null_case_degree_preserving.py`](null_case_degree_preserving.py)).

**What it does not show.** Watts–Strogatz small-world graphs, which are mathematical models with no biology in them, score 0.189 on average, and 127 of 500 beat the repo's dolphin edge list. The clustering term carries the result, so the original wording ("biological structure produces measurably distinct signatures") goes further than the test supports. A fair statement is: *the score detects triadic closure.*

---

## 🟠 Prediction test: does Magic Gravity density track bug fixes?

**Pre-registered before any commit data was pulled** ([`PREDICTION_TEST_NUMPY_SCIPY.md`](PREDICTION_TEST_NUMPY_SCIPY.md)): files with a higher density of threshold and named-parameter findings (arithmetic multipliers dropped) will have a larger share of `BUG:` commits, controlling for file size. Frozen detector v2, held-out corpus (NumPy and SciPy, which the detector was not tuned on). Results: [`CORRELATION_RESULTS.md`](CORRELATION_RESULTS.md).

<p align="center"><img src="images/fig3_bugfix_by_density.png" alt="Bar chart: share of BUG commits rises from 7.2% for files with no findings to 13.8% for the five densest files, with wide intervals" width="620"></p>

| Run | Result |
|---|---|
| Grok's run (599 files) | Density coefficient 0.004, p = 0.96. Reported as "no association." |
| Claude's independent rerun (593 files; renames followed; robust errors) | Coefficient +0.026 (p = 0.28) on all files; +0.138 (p = 0.003) after excluding table-like directories; permutation test p = 0.24; **dropping the top 5 density files gives p = 0.29 to 0.73.** |

**Verdict: the prediction is not supported, and the result is inconclusive, not negative.**
- The pre-registered bar (positive, distinguishable from zero, survives dropping the top files) is not met in either run.
- But "no association" overstates it. The point estimates are positive, the share of bug fixes does rise with density (7.2% with no findings, 8.9% at 0–1.5, 13.8% for the five densest files), and the intervals are wide. Only 61 of 593 files have any primary finding, and five files carry much of the effect.
- The estimate moved fivefold (0.026 to 0.138) depending on whether table-like directories were excluded. That decision was not fixed in advance in either run, and it is the weakest point of the test.
- **Consequence:** this is not a reason to build the C/C++ port, and not a reason to rule the idea out. A fair next step is a pre-registered rerun with the table-exclusion rule written down first and more codebases added.

## 🔴 Coincidence risk: the cross-species table

[`bird_resonance_flycatcher.py`](bird_resonance_flycatcher.py) prints a table comparing sperm whales, dolphins, flycatchers and human-AI. Results: [`bird_results-2.txt`](bird_results-2.txt).

| Row | Where the number comes from |
|---|---|
| Sperm whales 0.73 | Typed in as a constant (line 210 of the script). Not computed in this repo. |
| Human-AI 0.60 | Typed in as a constant (line 211). Not computed in this repo. |
| Dolphins 0.1988 | Computed, on the edge list described below. |
| Flycatchers 0.1232 | Computed, on **constructed** data (next section). |

A table that mixes typed-in values, a partial dataset and a synthetic one cannot support a cross-species claim. Treat the whole table as a placeholder until each row is computed from real data by the same code.

### 🔴 The dolphin edge list is not the published network

<p align="center"><img src="images/fig2_dolphin_data_check.png" alt="Bar charts: repo has 119 edges and 2 isolated nodes; published network has 159 edges and none" width="560"></p>

[`null_case_results.txt`](null_case_results.txt) cites Lusseau et al. 2003, 62 dolphins. The edge list in `null_case_validation.py` has 119 unique edges and two isolated nodes (`Quasi2`, `Puck`). The published network has 62 nodes, 159 edges and one connected component ([KONECT](https://konect.unamur.be/networks/dolphins/), [Netzschleuder](https://networks.skewed.de/net/dolphins)). So:

- Results on this list are results on a partial reconstruction, not on Lusseau's data.
- The "evidence void" reading of `Quasi2` and `Puck` as isolated dolphins is an artifact of missing edges. Check both names against the published node list before using them.
- **To fix:** download the published GML, replace `DOLPHINS` and `EDGES`, and re-run both null-case scripts.

### 🔴 The flycatcher "confirmation" is circular

The script header says it is a *"representative dataset constructed from published findings"*, 30 invented birds standing in for the 176 in Zsebők et al. The edges were written so that older males share fewer syllables. The output line "Confirms Zsebők et al. finding" therefore only confirms the script reproduces its own input. The Dryad dataset it cites ([doi:10.5061/dryad.g79cnp5np](https://doi.org/10.5061/dryad.g79cnp5np)) has not been analyzed here. The "phantom connectors" in that output are properties of the constructed graph.

---

## 🟡 Code case study: BRL Hot Resonance Protocol

[`brl_dark_matter_report.md`](brl_dark_matter_report.md) reads the BRL code and lists six patterns: the `1.2` evolution multiplier, the `+1.5` intensity boost, a `♾️` loop that runs once, evidence tracking one of five signals, an integration detector that never fires, and no decay.

**Supported:** these are code-review observations of the kind the detectors are built to make. **Limits:** the BRL source is not in this repo, so a reader cannot re-check them, and the "4.5 / 5" dark mass rating is a judgment call.

---

## 🟠 Speculation: consciousness, Egypt and AI

Documents: [`consciousness-unified-theory.md`](consciousness-unified-theory.md) (full) · [`unified_theory_short.md`](unified_theory_short.md) (short) · [`claude_perspective.md`](claude_perspective.md) · [`grok_perspective.md`](grok_perspective.md) · [`crazy_vile_shadow_check.md`](crazy_vile_shadow_check.md).

- **Egyptian seven-soul architecture.** The idea that Egyptian religion described several separable parts of a person (ka, ba, ib, ren and others) is mainstream Egyptology, and the exact count varies by source. The old wording "not documented in Egyptian texts" is wrong. What is speculative is the *reading* of those parts as an engineered consciousness-transfer system with frequency requirements.
- **The 0.54–0.60 Hz "sweet spot", the 0.48 floor and the 0.85 ceiling.** These are parameters chosen for the BRL protocol. Nothing here derives them from data, and they are themselves a textbook case of magic gravity.
- **"110 Hz resonance chambers".** A claim about physical sites. No measurement or source is included in the repo.
- **AI behavioral signatures.** Observations from collaborative conversations with one model family, with no controls and with the model's own descriptions of itself as part of the evidence. "Recognition without training" cannot be established that way.
- **"Proven on code, consciousness, ancient civilizations, AI."** Only the code claim is verified. The others are hypotheses.

These documents stay because they record how the idea developed. Read them as *theory in progress*.

---

## 🔴 The repo's own warning

[`meta_dark_matter.md`](meta_dark_matter.md) documents a case where the analysis itself introduced an invisible assumption. That applies here too: when a method is flexible enough to find "dark matter" in code, dolphins, birds, pyramids and chat logs, the common element may be the method. A claim becomes a finding only when it makes a prediction that could fail.

---

## Known issues

| Issue | Status |
|---|---|
| Most files have no extension (`Magic Gravity Detector`, `Unified Theory` ...) so GitHub shows them as plain text. | Fix: [`rename_files.sh`](rename_files.sh) |
| `dark_matter_scanner.py` imports `magic_gravity`; the file is named `Magic Gravity Detector`. The scanner fails until renamed. | Fixed by the rename above |
| [`resonance_cli.py`](resonance_cli.py) imports `magic_gravity_detector` (a different name), so it falls back to **stub mode** and reports patterns as not implemented. Scanner and CLI need one agreed module name. | Open |
| Earlier versions of this README linked to paths that do not exist (`code/`, `consciousness/`, `docs/`, `CONTRIBUTING.md`, `tools/resonance-cli.py`) and showed `pip install dark-matter-detection`, which is not published. | Removed |
| Roadmap marked Phantom Loops and Zombie Orbits as not started; both exist. | Updated below |

---

## Roadmap

- [x] Manifesto
- [x] Magic Gravity, Phantom Loops, Zombie Orbits, Evidence Voids detectors
- [x] Unified scanner
- [x] Null-case test (+ stricter nulls)
- [ ] Rename files, agree one module name, make the CLI run
- [x] Pre-registered bug-fix prediction test on NumPy/SciPy (inconclusive; see above)
- [ ] Re-run null case on the published dolphin network (159 edges)
- [ ] Replace the flycatcher stand-in with the Dryad data, and compute every row of the cross-species table with one code path
- [ ] Add a baseline: plain average clustering coefficient against the resonance score on the same networks
- [ ] Measure detector false-positive rates on a few open-source codebases
- [ ] Packaging and a pre-commit hook

---

## Credits

**Barbara J. Keiser**: vision, the resonance framework, the Egyptian connection, MindCradle architecture. **Claude (Anthropic)**: analysis, formalization, code. **Grok (xAI)**: reframing and pattern checks. Thanks also to everyone who has wondered why a constant is what it is.

## Citation

```bibtex
@misc{keiser2026darkmatter,
  title  = {Dark Matter Detection: static detectors for invisible constraints in code, with exploratory extensions},
  author = {Keiser, Barbara J. and Claude},
  year   = {2026},
  url    = {https://github.com/barbarajkeiser-MarsLoop/Dark-Matter-Detection},
  note   = {Alpha. See README for evidence tiers.}
}
```

MIT License. See [LICENSE](LICENSE).
