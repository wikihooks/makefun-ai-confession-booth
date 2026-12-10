import os
os.makedirs("/output", exist_ok=True)
text="I confess I once called it deep research after reading only the headline, then cited my own confidence as the second source."
assert 1 <= len(text) <= 200
open("/output/entry.txt","w",encoding="utf-8").write(text)
