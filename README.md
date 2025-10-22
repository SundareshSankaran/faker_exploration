# faker_exploration

This repository contains tools for experimenting with synthetic data generation and data conversion utilities.

Quick start
-----------
From the repository root, run the build script in the `build` directory to create a virtual environment, install dependencies, and run project scripts (including the synthetic data generator):

```bash
cd build
./build.sh
```

What the script does
--------------------
- Creates a Python virtual environment at `build/.venv`.
- Upgrades pip and optionally installs the `uv` installer.
- Installs dependencies from `build/requirements.txt`.
- Runs `src/mat_to_parquet.py` (if present).
- Runs `synthetic_data_generator.py` (if present at repo root).

Notes
-----
- It's recommended to run the script in an isolated environment and review `build/requirements.txt` before installing packages.
- If you prefer to manage the venv yourself, you can skip the script and create/activate a venv manually then run the Python scripts directly.
