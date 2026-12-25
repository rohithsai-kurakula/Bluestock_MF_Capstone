import subprocess
import sys

scripts = [
    "scripts/etl_pipeline.py",
    "scripts/compute_metrics.py",
    "scripts/recommender.py",
]

for script in scripts:
    print(f"\nRunning {script}...")
    subprocess.run([sys.executable, script], check=True)

print("\nPipeline completed successfully.")