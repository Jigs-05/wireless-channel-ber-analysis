
import numpy as np
import matplotlib.pyplot as plt

# 1. Generate random binary data
np.random.seed(42)

num_bits = 10000
bits = np.random.randint(0, 2, num_bits)

# 2. BPSK modulation: 0 -> -1, 1 -> +1
symbols = 2 * bits - 1

# 3. Generate Rayleigh fading channel
h_rayleigh = np.sqrt(
    np.random.normal(0, np.sqrt(0.5), num_bits)**2 +
    np.random.normal(0, np.sqrt(0.5), num_bits)**2
)

rayleigh_signal = h_rayleigh * symbols

# 4. Generate Rician fading channel
K = 3

h_rician = np.sqrt(
    (np.sqrt(K / (K + 1)) +
     np.random.normal(0, np.sqrt(1 / (2 * (K + 1))), num_bits))**2
    +
    np.random.normal(0, np.sqrt(1 / (2 * (K + 1))), num_bits)**2
)

rician_signal = h_rician * symbols

# 5. Function to calculate Bit Error Rate
def calculate_ber(received_signal):
    detected_bits = (received_signal >= 0).astype(int)
    errors = np.sum(bits != detected_bits)
    return errors / num_bits

# 6. Calculate BER at different SNR values
snr_values = [0, 2, 4, 6, 8, 10]

awgn_ber = []
rayleigh_ber = []
rician_ber = []

for snr_db in snr_values:

    # Convert SNR from dB to linear scale
    snr_linear = 10 ** (snr_db / 10)

    # Generate Gaussian noise
    noise = np.random.normal(
        0, np.sqrt(1 / (2 * snr_linear)), num_bits
    )

    # AWGN channel
    awgn_received = symbols + noise
    awgn_ber.append(calculate_ber(awgn_received))

    # Rayleigh channel
    rayleigh_received = rayleigh_signal + noise
    rayleigh_ber.append(calculate_ber(rayleigh_received))

    # Rician channel
    rician_received = rician_signal + noise
    rician_ber.append(calculate_ber(rician_received))

    print(
        f"SNR: {snr_db} dB | "
        f"AWGN: {awgn_ber[-1]:.5f} | "
        f"Rayleigh: {rayleigh_ber[-1]:.5f} | "
        f"Rician: {rician_ber[-1]:.5f}"
    )

# 7. Plot BER comparison
plt.figure(figsize=(8, 5))

plt.semilogy(snr_values, awgn_ber, 'o-', label="AWGN")
plt.semilogy(snr_values, rayleigh_ber, 's-', label="Rayleigh")
plt.semilogy(snr_values, rician_ber, '^-', label="Rician")

plt.xlabel("SNR (dB)")
plt.ylabel("Bit Error Rate (BER)")
plt.title("BER Comparison: AWGN, Rayleigh and Rician Fading")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("ber_comparison.png", dpi=300)
plt.show()
