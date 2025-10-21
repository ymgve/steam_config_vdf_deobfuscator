import sys

from obfuscator import *
from simplevdf import *

def recursively_check(config, obfuscatekey, path=b""):
    for key, value in config.items():
        fullkey = path + b"/" + key
        if type(value) is dict:
            recursively_check(value, obfuscatekey, fullkey)
        else:
            if value.startswith(b"02000000"):
                value = value.decode("ascii")
                ptext = deobfuscate(value, obfuscatekey)
                print(fullkey, ptext)

config = parse_text(open(sys.argv[1], "rb"))

obfuscatekey = int(config[b"InstallConfigStore"][b"Software"][b"Valve"][b"Steam"][b"MTBF"])

recursively_check(config, obfuscatekey)