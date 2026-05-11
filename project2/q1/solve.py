import os

bits = []

# The binary processes the images in reverse order
for i in range(5, 0, -1):
    filename = f"Item0{i}_cp.bmp"
    if not os.path.exists(filename):
        print(f"Error: Make sure {filename} is in the same directory!")
        exit()
        
    with open(filename, "rb") as f:
        # The encoding starts exactly at offset 2019
        f.seek(2019)
        
        # It loops 50 times per image to hide/skip data
        for j in range(50):
            if j % 5 == 0:
                # Every 5th iteration, it reads 8 bytes to reconstruct 1 byte of the flag
                for k in range(8):
                    # Extract the Least Significant Bit (LSB)
                    bits.append(f.read(1)[0] & 1)
            else:
                # Otherwise, it just skips a byte
                f.read(1)

# Reconstruct the bits back into bytes (Little Endian format)
flag_bytes = bytearray()
for i in range(0, len(bits), 8):
    byte_val = 0
    for j in range(8):
        if i + j < len(bits):
            byte_val |= (bits[i+j] << j)
    flag_bytes.append(byte_val)

# Clean up and print the final extracted flag
final_flag = flag_bytes.decode(errors='ignore').strip('\x00')
print("Here is your flag:")
print(final_flag)
