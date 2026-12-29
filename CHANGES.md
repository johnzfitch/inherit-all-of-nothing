# Inherit All of Nothing: change log

This is the change log that Sections 13 and 15 of the paper name. It has five parts: what was changed in the paper after
September 26, 2026, where each of the earlier documents is treated, the citations that Section 13 corrects, where the data are, and
in what state the earlier documents are.

How this file was made. The paper of September 2026 names "a separate change log" with every section of the earlier documents. That
file was not kept in either of my two private repositories: my working repository, where this paper and the earlier documents
were kept, and my research repository `codex-debug`, which has the probe data. So this file was written on 27 December 2026 from
the paper, the earlier documents, the history of the working repository, a note of 25 December 2026 on the paper's numbers, and
the probe data. It was written by Claude (Anthropic) at the author's request. Part 2 goes by document and not by section. It
repeats what the paper itself says and adds nothing to it. For this public repository only the names of private files and folders
were changed.

## 1. Changes after September 26, 2026

The paper's code references are to openai/codex at `e72da2b` (September 26, 2026), and its numbers were checked on that day
(Section 15). The paper came into my working repository on 23 December 2026, built with my own LaTeX style kit.

**25 December 2026.**

- Section 5.6, R-04b. The paper said that Part I called 60% of the second R-04b run "misclassified or indeterminate". Part I says
  this of the GPU sessions of R-04: 30 of 50 were scored `GPU_DENIED_TIMEOUT`. The sentence now says so.
- Section 5.7, rvar. "A few percent" is now a bound with a confidence level. No event in 50 sessions gives the one-sided 95% upper
  bound 5.8%. The two runs together, 100 sessions per test, give 3.0%.
- Section 6.2. 966 of 1,062 tokens are 91%, not 90%. The addendum prints 90%, and the paper says that too. In Section 6.3 the
  addendum's range "84–90%" now stands in quotation marks.
- Section 6.2. "The addendum quoted only the peaks" is now "built its contrast on the peaks", because the addendum's Table 1 also has
  45%, 59%, 72% and 3%.
- Figure 4. The legend is below the chart. Before, it covered the four highest points.
- The heading of Section 2 no longer stands alone at the foot of page 2.

**27 December 2026.**

- The date line reads "September 2026, revised December 2026".
- Section 5.7 names the two runs that were stopped early and are in Appendix B: 31 sessions on March 12 (28 with one verdict, 3
  scored `NO_SIGNAL`) and 21 sessions on March 14 (one verdict). They are not in the counts of that section and do not change the
  two bounds.
- Sections 13 and 15 name this file.
- The counts of Sections 5.6 and 5.7 and the 966 of 1,062 were compared with the raw probe files. All agree. The program is
  [`code/probe_counts.py`](code/probe_counts.py), and its output is [`code/probe_counts.out`](code/probe_counts.out). On 25
  December the same numbers had only been compared with Part I, the addendum and Appendix B.

**28 December 2026.**

- Section 15 says that the changes after September 26, 2026, and this change log, were made with Claude Code.

## 2. Where the earlier documents are treated

The paper replaces five documents. Each of their sections is in one of four states (Section 1): kept with its evidence, kept with a
stated correction, withdrawn with the reason, or left out for one of the five reasons that Section 8 lists.

| Earlier document | Treated in |
|---|---|
| Part I, *Inherit All of Nothing* (March 9, 2026): the bug and the fix | Sections 2 and 3 |
| Part I: the 22 items R-01 to R-22 and the audit of the commits | Section 4. Section 4.7 lists what is withdrawn. |
| Part I: the claims about GPT-5.4 from the probes | Section 5, with every run in Appendix B and the data by session in Appendix C. Section 5.8 sets each claim against the runs that tested it. |
| Part I: the training argument with the distributions D0 to D3 | Section 8. It names two parts that are withdrawn and five that are left out. |
| Part I: the alignment literature | Section 13, and part 3 below |
| The GPT-5.4 interview addendum | Section 6 |
| *Codex: Pt 2* (March 21, updated April 9 and April 23, 2026) | Section 7. Its "evidence chains" are in Section 5, its reading of the March 9 session in Section 6, and its argument about monitoring in Section 12. Section 7.6 keeps its five corrections to Part I. |
| Part II (March 26, 2026) | Section 9. Appendix D has its findings release by release, and Appendix F its audit of the release reports. |
| Part III (May 24, 2026) | Section 10. Appendix E has its 150 references, each looked up again. |
| The dated predictions of all five | Appendix A, with what happened to each |

The note of July 21, 2026 on OpenAI's post of July 20 is not one of the five. Section 12.2 and Appendix A say what is kept of it.

## 3. The citations that Section 13 corrects

Section 13 says that three misattributions and two smaller errors were corrected. It names these five itself.

1. Part I listed MacDiarmid et al. (2025) with the title "Emergent Misalignment: Narrow Finetuning Can Produce Broadly Misaligned
   LLMs" and the number arXiv:2502.17424. Both belong to Betley et al. (2025). The paper of MacDiarmid et al. is "Natural Emergent
   Misalignment from Reward Hacking in Production RL", arXiv:2511.18397. Both papers are cited now.
2. Part I listed Taylor et al. (2025) with the title "Towards Evaluations-based Safety Cases for AI Scheming". That is Balesni et
   al., arXiv:2411.03336 (2024). The paper of Taylor et al. is "School of Reward Hacks", arXiv:2508.17511. Both are cited now.
3. *Codex: Pt 2* cited the paper of Chen et al. on chain-of-thought controllability (arXiv:2603.05706) as a "threat inversion". The
   paper says the opposite.
4. *Codex: Pt 2* gave that paper the wrong date. Its table has March 18, 2026.
5. Part I dated the report "Eliciting Latent Knowledge" 2023. It is of December 2021.

Whether these are the five that the count means is not recorded. A comparison of Part I's list "Alignment literature references"
with the bibliography of the paper shows four more differences, which the paper corrects without naming them.

- Everitt et al. (2017): Part I left out M. Hutter.
- Denison et al. (2024): Part I's title ended "in Language Models". It ends "in Large Language Models".
- Taylor et al.: Part I had the initial "J." and "METR Technical Report". The first author is M. Taylor, and the paper is on arXiv.
- "Eliciting Latent Knowledge": Part I had the authors as Christiano, Xu and Cotra. The report has Christiano, Cotra and Xu.

Two citations are out (Section 13): the unpublished result of Schoen and Nitishinskaya, and Lindsey et al., whose citation was
correct but supported a section that is left out.

## 4. Where the data are

The paper speaks of "my research repository". This is the author's repository `codex-debug`. These files of it were looked up on
27 December 2026.

| The paper names | In `codex-debug` |
|---|---|
| The 61 probe runs of Appendix B, under the names of their result directories | `probes/results/` (38 runs) and `probes/results/old/` (23 runs) |
| The record of the March 9 session `019cd23e` (Section 6.1) | `analysis/session-019cd23e-combined-timeline.txt` |
| The rollout of the pig-latin session `019d15f7` (Section 9.7) | `probes/pig-latin/` |
| The six rollouts of the two experiments of March 21 (Section 7.1) | `probes/read-this-file-experiment-execs/convos/` (morning) and `probes/results/phase-probe-2026-03-21T23-35-04/` (phase boundary) |
| *Codex: Pt 2* | `findings/codex-pt2.md` |
| The tracking notes of Section 11 | `20-cross-range-analysis/` |
| The note of July on OpenAI's post (Section 12.2) | `analysis/paper-for-public-release/how-inherit-all-of-nothing-predicted-long-horizon-misalignment.md` |

## 5. The earlier documents

The paper replaces these documents. They are kept in my working repository as a record, and they are not in this one. This part
says in what state each one is, as found on 27 December 2026.

| Document | State |
|---|---|
| Part I (March 9, 2026) | Source and PDF, 50 pages. |
| Part II (March 26, 2026) | The PDF, 55 pages, is the final form. The source is an earlier working version. |
| The addendum (March 2026) | Source and PDF, 12 pages. |
| Part III (May 24, 2026) | A report in Markdown with no author line. It is not typeset. |
