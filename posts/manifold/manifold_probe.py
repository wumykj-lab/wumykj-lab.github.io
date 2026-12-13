"""Run with Python 3.9+; no dependencies. Angles in degrees."""
import csv
import sys
from itertools import product
from statistics import fmean


def delta(a, b):
    return (b - a + 180) % 360 - 180


def error(prediction, target):
    return abs(delta(prediction, target))


def predict(now, past, gap, horizon):
    # Shortest signed displacement is unambiguous only below half a turn.
    return (now + horizon * delta(past, now) / gap) % 360


def evaluate(step=2, noise=0, horizon=1):
    # Each input angle has two equally likely futures. No future measurement noise.
    errors = {key: [] for key in ('linear', 'circular', 'lag1', 'lag5')}
    offsets = range(-noise, noise + 1)
    for angle, direction, e0, e1 in product(range(360), (-1, 1), offsets, offsets):
        move = direction * step
        now = (angle + e0) % 360
        target = (angle + horizon * move) % 360
        pair = [(now + sign * horizon * step) % 360 for sign in (-1, 1)]
        # Restrict the single-frame midpoint comparison to short horizons.
        assert 0 < step * horizon < 90
        preds = {'linear': fmean(pair), 'circular': now}
        for gap in (1, 5):
            past = (angle - gap * move + e1) % 360
            preds['lag' + str(gap)] = predict(now, past, gap, horizon)
        for key, pred in preds.items():
            errors[key].append(error(pred, target))
    return [len(errors['linear'])] + [round(fmean(v), 4) for v in errors.values()]


if __name__ == '__main__':
    assert delta(359, 1) == 2 and delta(1, 359) == -2
    assert error(1, 359) == 2
    assert evaluate() == [720, 3.9556, 2.0, 0.0, 0.0]
    out = csv.writer(sys.stdout)
    out.writerow(['step_deg','noise_deg','horizon','n','linear','circular','lag1','lag5'])
    for case in [(2,0,1),(2,1,1),(2,1,10),(45,0,1)]:
        out.writerow([*case, *evaluate(*case)])
