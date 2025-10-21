
def _read_str_bin(bs):
    res = b""
    while True:
        c = bs.read(1)
        if c == b"\x00":
            break
            
        res += c
        
    return res
        
def parse_bin(bs, lowercase_keys=False):
    res = {}
    while True:
        c = bs.read(1)
        if c == b"\x00":
            key = _read_str_bin(bs)
            val = parse_bin(bs)
        elif c == b"\x01":
            key = _read_str_bin(bs)
            val = _read_str_bin(bs)
        elif c == b"\x08":
            break
        else:
            raise Exception()
            
        if lowercase_keys:
            key = key.lower()
            
        res[key] = val
        
    return res
    
def _read_str_text(bs):
    res = bytearray()
    while True:
        c = bs.read(1)
        if len(c) == 0:
            raise Exception("terminated inside string")
            
        if c == b"\"":
            return res
            
        if c == b"\\":
            c = bs.read(1)
        
        res += c

def _read_entry(bs):
    c = None
    while True:
        c = bs.read(1)
        if len(c) == 0:
            c = None
            break
            
        if c not in b" \n\r\t":
            break
            
    if c == b"\"":
        s = _read_str_text(bs)
        return "str", bytes(s)
        
    elif c == b"{":
        return "dict", parse_text(bs, True)
        
    elif c == b"}":
        return "end", None
        
    elif c == None:
        return "eof", None
        
    else:
        raise Exception("unknown", c)
        
def parse_text(bs, inside=False):
    res = {}
    while True:
        datatype, key = _read_entry(bs)
        if datatype == "eof":
            if inside:
                raise Exception("eof encountered inside")
            else:
                break
                
        if datatype == "end":
            break
            
        datatype, val = _read_entry(bs)
        
        if key in res:
            if type(res[key]) != list:
                res[key] = [res[key]]
            res[key].append(val)
            
        else:
            res[key] = val
            
        # if key in res:
            # raise Exception("Duplicate key", key)
            
    
    return res