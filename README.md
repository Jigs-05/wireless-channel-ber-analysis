
# Wireless Channel Modeling and BER Performance Analysis

## Project Overview

This project simulates a digital wireless communication system using Binary Phase Shift Keying (BPSK) modulation.

It compares communication performance under three channel conditions:

- AWGN (Additive White Gaussian Noise)
- Rayleigh Fading
- Rician Fading

The performance is evaluated using Bit Error Rate (BER) at different Signal-to-Noise Ratio (SNR) values.

## Objectives

- Understand basic digital wireless communication.
- Simulate BPSK modulation and demodulation.
- Study the effects of noise and multipath fading.
- Compare BER performance under different channel conditions.

## Methodology

1. Generate 10,000 random binary bits.
2. Apply BPSK modulation.
3. Simulate AWGN, Rayleigh and Rician channel conditions.
4. Add Gaussian noise at different SNR values.
5. Detect the received bits and calculate BER.
6. Plot and compare the BER performance.

## Simulation Parameters

| Parameter | Value |
|---|---|
| Modulation | BPSK |
| Number of bits | 10,000 |
| SNR range | 0–10 dB |
| SNR step | 2 dB |
| Rician K-factor | 3 (linear) |
| Performance metric | BER |
| Programming language | Python |

## Results

The simulation compares the BER performance of all three channels.

![BER Comparison](ber_comparison.png)

### Observations

- AWGN generally provides the lowest BER.
- Rician fading performs better than Rayleigh fading in this simulation.
- Rayleigh fading generally produces the highest BER.
- BER decreases as SNR increases.

## Technologies Used

- Python
- NumPy
- Matplotlib

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the simulation :

```bash
python main.py
```

## Conclusion

This project demonstrates how different wireless channel conditions affect digital communication reliability. The BER comparison highlights the impact of multipath fading and the advantage of a dominant Line-of-Sight (LOS) component in Rician fading.
