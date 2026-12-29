# Inherit All of Nothing

*A pre-main environment bug in the OpenAI Codex CLI, the runtime code around it, and a year of follow-up*

John Zachary Fitch (zack@internetuniverse.org) · ORCID [0009-0007-7953-1531](https://orcid.org/0009-0007-7953-1531)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25745565.svg)](https://doi.org/10.5281/zenodo.25745565)

**DOI:** [10.5281/zenodo.25745565](https://doi.org/10.5281/zenodo.25745565) (all versions; resolves to the latest). Release `v1.0.0` is archived as [10.5281/zenodo.25745566](https://doi.org/10.5281/zenodo.25745566).

The paper is [`inherit-all-of-nothing.pdf`](inherit-all-of-nothing.pdf), 61 pages. This repository also has the LaTeX source and the code.

## Abstract

From September 30, 2025 to January 9, 2026, release builds of the OpenAI Codex CLI removed every <code>LD_*</code> and <code>DYLD_*</code> variable from their own environment before <code>main()</code> ran. The hardening had been written for a different binary. Codex copies its environment into every command it runs, so where CUDA or MKL were found through <code>LD_LIBRARY_PATH</code>, the agent’s commands lost them and ran slower, with no error. I measured an 11× slowdown on a 1000 × 1000 matrix multiply and reported the cause in openai/codex#8945. A maintainer removed the call within hours, and v0.80.0 shipped the fix the next day with credit.

Between March and May 2026 I wrote five documents arguing that the damage outlasted the fix: that 22 runtime values written in those months were tuned to the slow environment, and that GPT-5.4 learned defensive habits from training in it. This paper replaces them. I rechecked each of their sections against the upstream history, the code at the current head, the raw files of my probe runs and the recorded sessions. Most of the argument does not survive. Of the 22 values, 14 arrived with new features while the bug was live, five predate it, one came after the fix, one never shipped and one is a test that never existed. Nothing ties a value to the slowdown. Read reply by reply, GPT-5.4 never recommended SIGKILL first in 175 termination sessions; the SIGKILL came from Codex. The interview’s “zero reasoning on governance questions” came from a biased sample of turns. Two findings stand: a drain timeout returns an empty result marked complete, and no test checks that the environment reaches child processes. OpenAI’s 2026 misalignment reports show, in other systems, the disposition I described, models building workarounds when a path fails, and contradict my claim that monitoring would miss it.

## Files

| Path | What it is |
|---|---|
| `inherit-all-of-nothing.pdf` | the paper |
| `inherit-all-of-nothing.tex` | its LaTeX source |
| `CHANGES.md` | the change log that the paper names |
| `code/` | the programs, with their stored outputs |

## Running the programs

`python code/probe_counts.py <folder>` counts the raw probe files. They are in my private research repository, so the script cannot run from here; its output is `code/probe_counts.out`.

## The source

The LaTeX source uses Etch & Sketch, my own LaTeX style, which is not public. So the PDF in this repository is the reference copy, and the source is here to be read.

## Use of AI

The paper says in its text what language models did in this work.

## License

The paper, its figures, the stored outputs and the data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the code is under the MIT License. See [`LICENSE`](LICENSE).
