#!/usr/bin/python3

import subprocess
import os

triple = next(
    line.split(": ")[1]
    for line in subprocess.check_output(["rustc", "-vV"], text=True).splitlines()
    if line.startswith("host:")
)

print(f"Using target {triple}")

env = os.environ.copy()
env["RUSTFLAGS"] = "-Zsanitizer=address"
#subprocess.run("env", env=env)
process = subprocess.run(["cargo","+nightly","test","-Zbuild-std", "--target", triple], env=env)