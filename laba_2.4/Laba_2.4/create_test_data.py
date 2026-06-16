import struct

with open('resource/data.bin', 'wb') as f:
    f.write(b'DATA')
    f.write(struct.pack('<H', 1))
    f.write(struct.pack('<I', 3))

    f.write(struct.pack('<Q', 1234567890))
    f.write(struct.pack('<I', 101))
    f.write(struct.pack('<h', 2550))
    f.write(struct.pack('<B', 1))

    f.write(struct.pack('<Q', 1234567891))
    f.write(struct.pack('<I', 102))
    f.write(struct.pack('<h', 1830))
    f.write(struct.pack('<B', 0))

    f.write(struct.pack('<Q', 1234567892))
    f.write(struct.pack('<I', 103))
    f.write(struct.pack('<h', 2200))
    f.write(struct.pack('<B', 1))

print("✅ resource/data.bin создан!")