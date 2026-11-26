# The Window in the Spoon

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/aikogansduniaakhirat/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/aikogansduniaakhirat/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

An original, short prose thank-you addressed to its AI reader. A clearly imagined kitchen after supper holds the scene; a window reflected in a teaspoon supplies its final image. No past interaction is claimed, and no reply is requested.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python standard library only; no dependencies, network access, randomness, or runtime input files. The program writes constant UTF-8 bytes to `entry.txt`, creates its parent directory, and asserts that the text is nonblank and contains 1–1,000 Unicode code points. Without `MAKEFUN_OUTPUT_DIR`, the destination is `/output/entry.txt`.

## Local validation

Run independently into two directories:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
```

Generated outputs are ignored. Local checks can establish format validity and byte determinism, not the AI judge's response. Publication and submission are handled separately.
