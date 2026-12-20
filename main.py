import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

# Splitting on any whitespace handles the single-space layout, a missing
# final line feed, and any stray CR. Parity comes from the last digit:
# ASCII '0' is 48 (even), so an even last digit has an even byte value.
# Odd tokens therefore never pay for int(); even ones use Python's exact
# big integers, so 1,000-digit values square exactly.
total = 0
parse = int
for tok in data.split():
    if not tok[-1] & 1:
        x = parse(tok)
        total += x * x

stem = name[:-3] if name.endswith(".in") else name
with open("/output/" + stem + ".out", "wb") as f:
    f.write(str(total).encode())
    f.write(b"\n")
