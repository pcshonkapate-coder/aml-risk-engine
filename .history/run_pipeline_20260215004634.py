import subprocess

# Use module paths (dots) instead of file paths (slashes)
modules = [
    "src.data_generation",
    "src.train_model",
    "src.anomaly_detection"
]

for module in modules:
    print(f"Running {module}...")
    # Added the '-m' flag here
    subprocess.run(["python3", "-m", module], check=True)

print("✅ All models trained successfully!")