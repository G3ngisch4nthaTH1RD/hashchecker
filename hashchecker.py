import hashlib
import sys

filename = sys.argv[1]

with open(filename, "rb") as f:
    digest = hashlib.file_digest(f, "sha256")
     
print(digest.hexdigest())
