"""Integer/float/complex arithmetic — note true vs floor division."""
print(20 / 3)       # 6.666...  true division
print(20 // 3)      # 6         floor division
print(20 % 3)       # 2
print(2 ** 80)      # arbitrary precision, no 'L' suffix
print(0b1011, 0o17, 0xFF)      # binary / octal / hex literals
print(int("10110", 2))          # 22
z = 5 + 3j
print(z.real, z.imag, abs(z))
