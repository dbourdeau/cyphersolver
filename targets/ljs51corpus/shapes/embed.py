"""Re-embed the occurrence images with a trained network, without training (after crop.py, when the sign list changed).

python targets/ljs51corpus/shapes/embed.py [--name cnn]

Reads output/ljs51/shapes/occ.json + occ/ and <name>.pt; writes feat_<name>.npy in occ.json order.
"""
import sys
import numpy as np
import torch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from features import load, within, gold, OUT
from train import Net, embed, arg


def main():
    name = arg('--name', 'cnn', str)
    occ, X = load()
    net = Net()
    net.load_state_dict(torch.load(OUT / f'{name}.pt'))
    F = embed(net, torch.from_numpy(X).unsqueeze(1))
    np.save(OUT / f'feat_{name}.npy', F)
    print(f'{name}: {len(F)} occurrences; within {within(occ, F):.3f} gold {gold(occ, F):.3f}')


if __name__ == '__main__':
    main()
