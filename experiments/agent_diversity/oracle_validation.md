# Oracle validation

Validation date: 2026-11-28

All 49 frozen tasks pass their reference solution, and both corrected local tasks reject the
no-op agent.

| Benchmark | Split | Result | Harbor job |
| --- | --- | ---: | --- |
| Course tasks | Development | 8/8 | `course-oracle-development` |
| Course tasks | Held-out | 21/21 | `course-oracle-held-out` plus the two corrected jobs below |
| SWE-bench Verified | Development | 5/5 | `swebench-oracle-development` |
| SWE-bench Verified | Held-out | 15/15 | `swebench-oracle-held-out` |

The first course held-out run exposed host checkout line-ending assumptions in
`meijo_replace_readme_word` and `moloo1_move_file`. Their verifiers expected hard-coded LF
bytes even though Docker correctly copied the CRLF source bytes from the Windows checkout.
Each verifier now compares against the exact source bytes installed in its image. The
superseding checks are:

| Task | Oracle | No-op |
| --- | ---: | ---: |
| `meijo_replace_readme_word` | 1 (`meijo-line-ending-oracle`) | 0 (`meijo-line-ending-nop`) |
| `moloo1_move_file` | 1 (`moloo1-line-ending-oracle`) | 0 (`moloo1-line-ending-nop`) |

The two zeroes in the original `course-oracle-held-out` job are therefore invalidated by the
corrected task checks; the other 19 trials in that job passed unchanged.
