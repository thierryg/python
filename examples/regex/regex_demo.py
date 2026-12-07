"""The re module: search, groups, named groups, substitution."""
from __future__ import annotations
import re

name_re = re.compile(r"(?P<first>\w+)\s+(?P<last>\w+)")
m = name_re.match("Bruno Normand, consultant")
if m:
    print(m.group("first"), m.group("last"), m.groupdict())

# findall + sub
text = "errors=3 warnings=7 errors=1"
print(re.findall(r"(\w+)=(\d+)", text))
print(re.sub(r"errors=\d+", "errors=0", text))

# clean an obfuscated email
email = "tony@tiremove_thisger.net"
print(re.sub(r"remove_this", "", email))
