# Sequence Lab

Explore how close a sequence gets to its limit and find the smallest index N for which every term from N onward has error strictly below ε.

## Try a boundary case

[Download Sequence Lab](https://github.com/ghostgamer098/sequence-lab/archive/refs/heads/main.zip), extract the ZIP and open `index.html` in a browser. The app works offline.

1. Select **n / (n + 2) → 1** and set ε to **0.10**.
2. Compare the points at 18 and 19. At 18, the error is 2/20 = 0.10. Equality fails the strict inequality.
3. At 19, the error is 2/21 ≈ 0.09524. Since 2/(n + 2) decreases, all later terms also qualify. **N = 19**.

Switch between 1/n and (−1)ⁿ/n. Their terms differ in sign at odd indices, but the graph stays the same because it plots absolute error.

## First contribution idea

Add 3/(n + 1) with limit 0. Include the proof and test the boundary at ε = 0.10. The error equals 0.10 at n = 29, so the first valid index is 30.

## Contributing

[Report a problem or propose a change](https://github.com/ghostgamer098/sequence-lab/issues/new). Include the sequence and ε value, what you expected and what happened. Corrections to explanations are welcome.

For a code change, fork the repository, edit `index.html` and add a case to `test.py`. Run these commands from the project folder with Python 3 in a virtual environment.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Open a pull request describing the change and the checks you ran. Python is only needed for automated browser tests.

[MIT license](LICENSE) · Initial version created with ChatGPT.
