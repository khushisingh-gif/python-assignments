# Assignment 8: Implement SciPy and print specific units in bytes
from scipy import constants

print("Binary prefixes (value in bytes):")
print("1 kibibyte (KiB) =", constants.kibi, "bytes")
print("1 mebibyte (MiB) =", constants.mebi, "bytes")
print("1 gibibyte (GiB) =", constants.gibi, "bytes")
print("1 tebibyte (TiB) =", constants.tebi, "bytes")
print("1 pebibyte (PiB) =", constants.pebi, "bytes")
