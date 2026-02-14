import subprocess

scripts = [
    "src/data_generation.py",
    "src/train_model.py",
    "src/anomaly_detection.py"
]

for script in scripts:
    print(f"Running {script}...")
    subprocess.run(["python", script], check=True)

print("✅ All models trained. Run 'streamlit run app/app.py' to start.")