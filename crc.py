
def crc(data, poly):

    bits = [int(x) for x in data]
    p = [int(x) for x in poly]

    n = len(p)

    # Append n-1 zeros
    bits += [0] * (n - 1)

    # CRC division using XOR
    for i in range(len(data)):

        if bits[i] == 1:

            for j in range(n):
                bits[i+j] ^= p[j]

    # Extract remainder
    rem = bits[-(n-1):]

    print("CRC:", ''.join(map(str, rem)))

    # Final transmitted data
    codeword = data + ''.join(map(str, rem))

    print("Transmitted data:", codeword)


# CRC-8
data = input("Enter data in binary: ")
poly = input("Enter CRC-8 polynomial in binary: ")

crc(data, poly)
