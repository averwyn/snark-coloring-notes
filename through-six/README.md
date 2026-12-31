# Locally irregular edge colorings at bipartite index six

[Manuscript](ThroughSix.pdf) · [中文摘要](Progress.md) · [Proof map](Proof-map.md) · [Source](ThroughSix.tex) · [Run table](Computations.tex)

This working paper gives a computer-assisted argument for [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15) at bipartite index **exactly six**, with no order bound. For the lower indices see the companion archive ThroughFive. External peer review is pending.

**Evidence available here.** The first checker ran all 19,493,767 roots. The supplementary checker finished 14,634,069 distinct roots before the run was paused. It shares the proposal routines with the first checker. It is neither an external review nor a second complete proof. Nothing about higher indices follows from the run by enumeration alone.

## Inspect the recorded runs

Run the commands from this directory with Python 3.10 or later, assertions enabled. Only the standard library is needed for these checks.

```text
python -B Hashes.py
python -B Audit.py --engine first
python -B Partial.py
python -B Dependencies/SmallPorts/Hashes.py
python -B Dependencies/SmallPorts/Verify.py
```

[Audit.py](Audit.py) checks the decompressed input digests, layout syntax, counts of free parity bits and root masks, and the four stages of all 206 batches in [the primary log](Recorded/first.jsonl). Each transfer must carry precisely the reported open records. No open record may remain at the end. Its reference output is [Reproduction.txt](Reproduction.txt). These checks cover bookkeeping. A fresh run of the checker is needed to reconstruct all derivations.

[Partial.py](Partial.py) separately audits [completed reports only](Recorded/second-partial.jsonl). It checks listed identities against the inputs, and compares the open records on common first and second passes to those of the primary checker. See [SecondStatus.txt](SecondStatus.txt). The final retries were scheduled early on the first implementation's second-pass list. We retain a retry only when that input matches the completed second implementation's handoff, with diagnostic data included. The count of completed roots is the sum over completed reports of submitted roots minus open roots. The interrupted batches contributed zero reports.

The full audit never treats this file as a finished second run. The option `Audit.py --engine both` is reserved for a fresh run directory with **two complete** JSONL files.

## Reproduce derivations

Use a recent GNU g++ with C++20, libstdc++ and OpenMP. The reference setup used Python 3.12 and GCC 14.2 on 64-bit Windows. Do not use Python optimization or define NDEBUG. The driver sets the OpenMP stack and the Windows linker stack. Choose an existing writable parent directory for `--work` or omit that option to create a fresh Run-* directory here.

```text
python -B Reproduce.py --sample --jobs 1
python -B Reproduce.py --full --engine first --jobs 4
python -B Reproduce.py --full --engine second --jobs 4
```

The sample command regenerates both complete layout lists, runs the independent orbit check and the arm table check, then tries the first 25 layouts of each type and six diagnostics in each selected engine. The sample run has passed. The two full commands can each take many hours. Each creates a fresh directory. Omitting `--engine` runs both engines there. The archive contains only source, data and reports. The native executables are rebuilt locally.

For the original full first run, batch scheduling scripts called the same C++ sources and retained every completed report and retry input. The portable driver [Reproduce.py](Reproduce.py) combines those operations. The driver itself was tested in sample mode. A change in node counts across implementations is permissible only if all required derivations close in a claimed complete run.

## File formats and assumptions

- [pure.txt.xz](Recorded/pure.txt.xz) has 85,470 layouts with six missed edges on one side. [bal.txt.xz](Recorded/bal.txt.xz) has 939,398 with three on each side. Decompress to ASCII with LF line endings. One row is one layout. The first word gives the crossing matching on terminals, or a dash for none. Subsequent words are position multisets. Section 3 specifies the order of free bits.
- Each JSONL line names a group and a half-open interval of layout indices. A null input means the initial list, an empty array means no retry, and subsequent nonempty input arrays are the full earlier residuals. Strings headed UNRESOLVED at a nonfinal pass are budget deferrals. They do not assert counterexamples.
- [SmallPorts](Dependencies/SmallPorts/README.md) supplies the two- and three-position reductions. The earlier ThroughFive enumeration is not needed to rerun the result at six.
- The first engine uses per-root limits of 20,000, 780,000, 9,000,000 and 70,000,000 recursive calls. The second uses 20,000, 780,000 and 70,000,000. The proposal step limit is 1,000,000 in both.
- [Software citation](CITATION.cff) and [rights](LICENSE.md) apply separately to code and manuscripts. The paper source uses the included Computations.tex.
