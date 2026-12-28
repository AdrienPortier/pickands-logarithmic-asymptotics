"""Simulated discrete constants H_alpha^delta (Dieker-Yakir ratio on delta*Z, window [-5, 5]).

Writes lattice_constants.csv, read by ../figure/lattice_figure.py. The values enter no proof.
"""
import csv
from pathlib import Path
import numpy as np

PATHS, T, SEED = 400_000, 5.0, 20261227
rng = np.random.default_rng(SEED)
rows = []
for alpha in (1.9, 1.95, 1.99):
    for delta in (0.05, 0.1, 0.2, 0.35, 0.6, 1.0, 1.5):
        n = int(np.ceil(T / delta))
        t = delta * np.concatenate([np.arange(-n, 0), np.arange(1, n + 1)])
        p = np.abs(t) ** alpha
        cov = 0.5 * (p[:, None] + p[None] - np.abs(t[:, None] - t[None]) ** alpha)
        w, v = np.linalg.eigh(cov)
        root = v * np.sqrt(np.clip(w, 0, None))
        q = []
        for _ in range(PATHS // 20_000):
            x = np.sqrt(2) * rng.standard_normal((20_000, len(t))) @ root.T - p
            m = np.maximum(x.max(1), 0)
            q.append(np.exp(m) / (delta * (1 + np.exp(x).sum(1))))
        q = np.concatenate(q)
        rows.append((alpha, delta, q.mean(), q.std() / np.sqrt(len(q))))
        print(*rows[-1])
with (Path(__file__).resolve().parent / 'lattice_constants.csv').open('w', newline='') as f:
    csv.writer(f).writerows([('alpha', 'delta', 'estimate', 'standard_error'), *rows])
