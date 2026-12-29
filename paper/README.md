# Programs of the paper

These are the programs of the paper, with the files they read and write. The Lean proofs are in the folder above and do not use them.

| Program | What it does | Named in | Time |
| --- | --- | --- | --- |
| `paper/compute.py` | Hermetic exact computations for endings of the 2-distance map on prime circulants. | Sections 1, 4, 7 | 3 s |
| `paper/figures/make_discovery_architecture.py` | Discovery and proof architecture for prime-order circulant endings. | Section 7 | 1 s |
| `paper/figures/make_hero.py` | Page-1 hero figure: endings of the 2-distance map on prime circulants. | Section 7 | 1 s |
| `paper/ouropen_emit.py` | Record computed values for the paper. | not named in the text | used by `compute.py` |

## What rests on a program

The paper's list of its claims ties no statement to a program.

## How to run

Go to the folder of a program and start it there with `python3`. The programs with a time were run so, in a fresh copy without their recorded output. They ended without an error and gave the recorded text files here again byte for byte. Pictures were not compared: they, their file sizes and their checksums depend on the drawing library.
The Python import scan found matplotlib, numpy.

These files belong to the edition 2026-12-18-v3 of the paper.

## Checksums

`SHA256SUMS` covers the files in this folder and its subfolders except this `README.md` and `SHA256SUMS` itself. Check them here with `shasum -a 256 -c SHA256SUMS`. These files are copies that differ from the originals the paper was built with:

- `numbers.json`: the name of the file format is neutral and notes of the build are left out. SHA-256 of the original: `d4c24f42d0714444694e0bfe10b3dbb06f73ce1fe7dab65e292f7a7713695363`; of this copy: `8eb999a87c2fdf6b6b53f6142ed239fcaded1a3e27f50dac7b0173dc67b6331d`.
- `ouropen_emit.py`: internal names in comments and messages are neutral, and the output always goes beside the script. Also, the description explains local file access. SHA-256 of the original: `f5a947a8a647e84e2a21dee47c8337de977d36fbbb3e87255c241f7c8753f99d`; of this copy: `e46084afd6a7709245362cf87a8d4a1d521dc233348d2c63a7a5fe151cdf1d5c`.
- `trust-boundary.json`: internal keys are left out and files are named as they lie in this folder; the checksums inside it are those of the originals. SHA-256 of the original: `6bc297f9e0beecf7b8a7735d6c9e347e709e5fb67423946cad5bd66cd80bfe92`; of this copy: `c4dea632d319eb391be3aa3a3f0bc0c196b96dac879b2cffea83ca531e89596e`.
