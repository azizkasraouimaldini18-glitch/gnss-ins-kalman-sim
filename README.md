# GNSS/INS Navigation Simulation with a Kalman Filter

Estimating a launch vehicle's position by fusing a noisy GNSS receiver with an
inertial sensor (accelerometer), using a linear Kalman filter in Python.

## Goal

Show, with simulated data and plots, that combining two imperfect sensors gives
a better position estimate than either sensor alone:

- **Accelerometer only:** smooth and high-rate, but integration errors drift without bound.
- **GNSS only:** no drift, but noisy, low-rate, and sometimes unavailable.
- **Kalman filter (both):** uses the accelerometer to predict and GNSS to correct.

## Progress

| Step | Content | Status |
|------|---------|--------|
| 1 | Project setup | done |
| 2 | True 2D ascent trajectory (~10 min) | to do |
| 3 | Accelerometer model: bias + noise, drift from double integration | to do |
| 4 | GNSS model: 1 Hz noisy position, 30 s outage | to do |
| 5 | Linear Kalman filter (state: position, velocity) | to do |
| 6 | Comparison: INS only vs GNSS only vs filter | to do |
| 7 | Error analysis: RMSE, error vs time, 3-sigma consistency | to do |
| 8 | Experiments: outage, noise levels, accelerometer bias | to do |
| 9 | Clean-up and documentation | to do |
| 10 | Optional: Monte Carlo analysis (100 runs) | to do |

## How to run (Windows PowerShell)

    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python setup_check.py

## Limitations (planned scope)

- 2D motion only, no attitude or rotation
- Simulated sensors with simple noise models
- Linear Kalman filter, not an error-state or extended filter

## References

- R. Labbe, Kalman and Bayesian Filters in Python (free online book)
