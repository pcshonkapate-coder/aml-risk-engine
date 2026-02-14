import subprocess
import os

# 1. ENSURE PACKAGE STRUCTURE
if not os.path.exists("src/__init__.py"):
    with open("src/__init__.py", "w") as f: pass

# 2. DEFINE FOLDERS
for folder in ["data/raw", "models", "data/feedback"]:
    os.makedirs(folder, exist_ok=True)

# 3. DEFINE MODULES TO EXECUTE
# Removed anomaly_detection unless you have created that specific file
modules = [
    "src.data_generation", 
    "src.train_model"
]

print("🚀 Starting Barclays-Grade AML Training Pipeline...")
print("-" * 50)

for module in modules:
    print(f"📦 Running {module}...")
    try:
        # We use 'check=True' so it stops if one step fails
        subprocess.run(["python3", "-m", module], check=True)
        print(f"✅ {module} completed successfully.\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error in {module}. Pipeline halted.")
        exit(1)

print("-" * 50)
print("🎯 All models trained and ready for deployment!")
print("👉 Run 'python3 -m streamlit run app/app.py' to start the dashboard.")