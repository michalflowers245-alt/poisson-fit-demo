# Contributing

Keep this project focused on an offline educational visualization of Poisson fitting.

Before opening a pull request:

1. Create and activate a virtual environment, then install `requirements.txt`.
2. Run `python -m unittest discover -s tests` and `python -m py_compile bus_poisson_fit.py`.
3. Open `index.html` in a browser and check play/pause and reset.
4. If changing the statistical model, document the assumptions and check the sample mean and displayed PMF against a small deterministic example.
5. Do not add real transit records, personal data, or external assets without confirming their license and updating `LICENSE-SCOPE.md`.

The automated tests cover the estimator and seeded synthetic samples only. They do not launch Matplotlib, verify a GUI backend, or export a GIF.
