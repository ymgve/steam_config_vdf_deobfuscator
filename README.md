# Deobfuscator for certain data inside Steam's config.vdf file

Valve uses a simple obfuscation format to store binary data inside the `config.vdf` file in Steam's `config`
directory. It is a simple 32-bit XOR based encryption algorithm, but I didn't find it documented anywhere else. The
most interesting data obfuscated this way is any password protected private betas you might be enrolled in, though
because of the way betas work, the actual beta password isn't stored - instead there's a 256bit access key that Steam
uses to authenticate your access.

Usage: `decode_config_vdf_values.py [path to your config.vdf file]`

NOTE: This obfuscation is NOT the same as the one used to encrypt the JWT token in `local.vdf`, which uses Windows
machine specific encryption, as detailed here: <https://github.com/darknight1050/SteamJWT>
