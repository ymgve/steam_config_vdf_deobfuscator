import random, struct

obf = (0x1739a3b0, 0xb8907fe1, 0x8290d3b7, 0x72839cd0, 0x242df096, 0x3829750b, 0x38de7a77, 0x72f0924c, 0x44783927, 0x01925372, 0x20902714, 0x27585920, 0x27890632, 0x82910476, 0x72906721, 0x28798904, 0x78592700)

def obfuscate(ptext, key):
    ctext = b"\x02\x00\x00\x00"

    k1 = key >> 0x1f
    k2 = key
    csum = 0
    
    res = b""
    while len(ptext) >= 4:
        k1 = (k1 + 0x25fe6761) & 0xffffffff
        k2 = (k2 + 1) & 0xffffffff
        d = struct.unpack("<I", ptext[0:4])[0]
        t = obf[k2 % 0x11] ^ k1 ^ d
        csum = (csum + d) & 0xffffffff
        
        ctext += struct.pack("<I", t)

        ptext = ptext[4:]
        
    ctext += ptext

    k1 = (k1 + 0x25fe6761) & 0xffffffff
    k2 = (k2 + 1) & 0xffffffff
    t = obf[k2 % 0x11] ^ k1 ^ csum
    
    ctext += struct.pack("<I", t)

    return ctext.hex()
    
def deobfuscate(data, key):
    data = bytes.fromhex(data)
    if data[0:4] != b"\x02\x00\x00\x00":
        raise Exception("wrong type of data")
        
    csumdata = data[-4:]
    ctext = data[4:-4]
    ptext = b""
    
    k1 = key >> 0x1f
    k2 = key
    csum = 0
    while len(ctext) >= 4:
        k1 = (k1 + 0x25fe6761) & 0xffffffff
        k2 = (k2 + 1) & 0xffffffff
        d = struct.unpack("<I", ctext[0:4])[0]
        t = obf[k2 % 0x11] ^ k1 ^ d
        csum = (csum + t) & 0xffffffff
        
        ptext += struct.pack("<I", t)
        
        ctext = ctext[4:]
        
    ptext += ctext
    
    k1 = (k1 + 0x25fe6761) & 0xffffffff
    k2 = (k2 + 1) & 0xffffffff
    t = obf[k2 % 0x11] ^ k1 ^ csum

    if struct.pack("<I", t) != csumdata:
        raise Exception("bad checksum!", hex(t))
    
    return ptext
        
if __name__ == "__main__":
    key = random.randint(0x10000, 0x7fffffff)
    data = b"some random data which length is not divisible by four!"
    
    ctext = obfuscate(data, key)
    ptext = deobfuscate(ctext, key)
    
    if data != ptext:
        raise Exception("Self check failed")
    else:
        print("self check OK")
