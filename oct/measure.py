"""Measure the vertical distance between the mask boundaries."""

import numpy as np


def thickness_profile(mask):
    """Return one distance in pixels per image column; empty columns are NaN."""
    mask = np.asarray(mask, dtype=bool)
    if mask.ndim != 2 or not all(mask.shape):
        raise ValueError("Expected a non-empty 2D mask array.")

    present = mask.any(axis=0)
    top = mask.argmax(axis=0)
    bottom = mask.shape[0] - 1 - mask[::-1].argmax(axis=0)
    return np.where(present, bottom - top, np.nan)
