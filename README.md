# maze-blitz-python

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Vishnu-PP/maze-blitz-python/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Vishnu-PP/maze-blitz-python/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fewest 4-directional steps from S to E (or -1) for a batch of grid mazes, in pure Python 3.13. Each maze becomes one flat bytearray padded with walls (one wall column per row also guards the left edge of the next row), and a bidirectional breadth-first search grows whichever frontier is smaller, one whole layer at a time, until the two searches touch. Reads /input/<id>.in, writes /output/<id>.out.

## Run it

```sh
mkdir -p /output && python3.13 main.py   # reads the one file in /input
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=2zcrh5r4&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
