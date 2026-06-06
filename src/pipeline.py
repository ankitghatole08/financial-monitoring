import subprocess
import sys

steps = [
    "src.data_generation",
    "src.load_to_postgres",
    "src.feature_engineering",
    "src.anomaly_detection",
    "src.network_analysis",
    "src.risk_propagation",
    "src.prioritize_alerts",
]

for step in steps:

    print(f"Running {step}")

    subprocess.run(
        [
            sys.executable,
            "-m",
            step
        ],
        check=True
    )

print("Pipeline Complete")