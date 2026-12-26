from hashlib import sha256
from pathlib import Path
root=Path(__file__).resolve().parent
lines=(root/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
for line in lines:
    h,p=line.split('  ',1)
    if sha256((root/p).read_bytes()).hexdigest()!=h:
        raise ValueError(f"Mismatch for {p}")
print('Verified',len(lines),'files.')
