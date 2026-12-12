
import numpy as np
import matplotlib.pyplot as plt

# Generate random binary data
num_bits = 1000
bits = np.random.randint(0, 2, num_bits)

print("First 20 transmitted bits:")
print(bits[:20])

print("Total number of bits:", len(bits))


# BPSK modulation
symbols = 2 * bits - 1

print("First 20 BPSK symbols:")
print(symbols[:20])


# Generate Rayleigh fading coefficients
h = np.sqrt(
    np.random.normal(0, np.sqrt(1/2), num_bits)**2 +
    np.random.normal(0, np.sqrt(1/2), num_bits)**2
)

# Apply Rayleigh fading
faded_signal = h * symbols
# Generate Rician fading coefficients
K = 3

h_rician = np.sqrt(
    (np.sqrt(K/(K+1)) + np.random.normal(0, np.sqrt(1/(2*(K+1))), num_bits))**2
    + np.random.normal(0, np.sqrt(1/(2*(K+1))), num_bits)**2
)

rician_faded_signal = h_rician * symbols

# BER calculation at different SNR values
snr_values = [0, 2, 4, 6, 8, 10]

ber_values = []
rayleigh_ber_values = []
rician_ber_values = []

for snr_db in snr_values:

    # Convert SNR from dB to linear scale
    snr_linear = 10 ** (snr_db / 10)

    # Generate AWGN noise
    noise = np.random.normal(
        0,
        np.sqrt(1 / (2 * snr_linear)),
        num_bits
    )

    # ---------------- AWGN CHANNEL ----------------

    received_signal = symbols + noise

    detected_bits = (received_signal >= 0).astype(int)

    errors = np.sum(bits != detected_bits)

    ber = errors / num_bits

    ber_values.append(ber)

    print(f"AWGN | SNR: {snr_db} dB | BER: {ber}")


    # ---------------- RAYLEIGH CHANNEL ----------------

    rayleigh_received = faded_signal + noise

    rayleigh_detected_bits = (
        rayleigh_received >= 0
    ).astype(int)

    rayleigh_errors = np.sum(
        bits != rayleigh_detected_bits
    )

    rayleigh_ber = rayleigh_errors / num_bits

    rayleigh_ber_values.append(rayleigh_ber)
    # RICIAN CHANNEL

    rician_received = rician_faded_signal + noise

    rician_detected_bits = (rician_received >= 0).astype(int)

    rician_errors = np.sum(bits != rician_detected_bits)

    rician_ber = rician_errors / num_bits

    rician_ber_values.append(rician_ber)

    print(f"Rician | SNR: {snr_db} dB | BER: {rician_ber}")
    
    print(f"Rayleigh | SNR: {snr_db} dB | BER: {rayleigh_ber}")


# ---------------- PLOT BER COMPARISON ----------------

plt.figure(figsize=(8, 5))

plt.plot(
    snr_values,
    ber_values,
    'o-',
    label="AWGN"
)

plt.plot(
    snr_values,
    rayleigh_ber_values,
    's-',
    label="Rayleigh"
)
plt.plot(snr_values, rician_ber_values, '^-', label="Rician")
plt.xlabel("SNR (dB)")
plt.ylabel("Bit Error Rate (BER)")
plt.title("BER Comparison: AWGN, Rayleigh and Rician Fading")

plt.legend()
plt.grid(True)
plt.yscale("log")

plt.savefig("ber_comparison.png", dpi=300)

plt.show()
