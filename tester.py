import random
from car import run

random.seed(1)
total = 100
failed = []

for i in range(total):
    speed = random.uniform(5, 30)       # m/s
    obstacle = random.uniform(30, 120)  # meters
    if not run(speed, obstacle)["success"]:
        failed.append((speed, obstacle))

print(f"Passed: {total - len(failed)}/{total}")
print(f"Failed: {len(failed)}/{total}")
for speed, obstacle in failed[:5]:
    print(f"  speed={speed:.1f} m/s, obstacle={obstacle:.1f} m")