"""Shared style for the chapter's conceptual figures (same conventions as figures/make_figures.py)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / 'chapter' / 'figs'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size': 8.5, 'axes.labelsize': 8.5, 'legend.fontsize': 7.5, 'xtick.labelsize': 7.5,
                     'ytick.labelsize': 7.5, 'lines.linewidth': 1.3, 'savefig.bbox': 'tight',
                     'mathtext.fontset': 'cm', 'font.family': 'serif', 'legend.frameon': False})
OI = ['#000000', '#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#56B4E9']
