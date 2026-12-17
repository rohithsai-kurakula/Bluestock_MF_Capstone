import subprocess
import sys

# 1. Create requirements.txt automatically
libraries = [
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "plotly",
    "sqlalchemy",
    "requests",
    "scipy",
    "jupyter"
]

with open("requirements.txt", "w") as f:
    for lib in libraries:
        f.write(lib + "\n")

print("requirements.txt created")

# 2. Install all libraries using Python
print("Installing libraries... please wait")
subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

print("All libraries installed successfully")