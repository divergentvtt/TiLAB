import matplotlib.pyplot as plt

# Digital codes
codes = list(range(8))

# DNL values
dnl = [0.1, -0.1, 0.2, -0.3, 0.1, 0.1, -0.2]

# INL values
inl = [0.1, 0.2, 0.1, 0.3, 0.0, 0.1, 0.2, 0.0]

# Plot DNL
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(codes[:-1], dnl, marker='o', linestyle='-')
plt.title('DNL Plot')
plt.xlabel('Digital Code')
plt.ylabel('DNL (LSB)')
plt.grid(True)

# Plot INL
plt.subplot(1, 2, 2)
plt.plot(codes, inl, marker='o', linestyle='-')
plt.title('INL Plot')
plt.xlabel('Digital Code')
plt.ylabel('INL (LSB)')
plt.grid(True)

plt.tight_layout()
plt.show()
