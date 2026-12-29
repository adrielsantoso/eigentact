# EigenTact

A simulated fingertip, built from scratch with linear algebra, to find which touches feel identical.

<p align="center">
  <img src="images/press.gif" width="600" alt="A soft pad of seven points joined by springs. Pressing points 0, 1, 3 and 5 in turn makes the pad sink, with the exact distance written at every point.">
</p>

*The pad so far. Each press is solved exactly, and the seven distances always add up to 1, the size of the push.*

## Status

In progress. The pad is seven points joined by springs. Each point also stands on its own base spring. I check every number exactly, using fractions and my own solver.

- [x] Build the pad, press any point and check that the forces balance
- [ ] Add three receptors and find the touches they miss
- [ ] Draw two different touches that feel identical

## Run the tests

Needs only Python 3, with no other packages.

```bash
python3 -m unittest
```
