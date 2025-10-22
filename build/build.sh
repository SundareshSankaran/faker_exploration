#!/usr/bin/env bash
set -euo pipefail
trap 'echo "Error occurred at line $LINENO. Exiting."; exit 1' ERR

# Move to the build directory so paths are relative to this script
cd "$(dirname "$0")"

# Check for required files
if [ ! -f requirements.txt ]; then
  echo "Error: requirements.txt not found in $(pwd)."
  exit 1
fi

# Create Python virtual environment
python3 -m venv .venv

# Activate the virtual environment
source .venv/bin/activate

# Upgrade pip and install uv (optional fast installer) if available
pip install --upgrade pip
pip install uv || true

# Install dependencies from requirements.txt using pip (uv is optional)
if command -v uv >/dev/null 2>&1; then
  uv pip install -r requirements.txt
else
  pip install -r requirements.txt
fi


# Run the synthetic data generator located at the repository root
if [ -f ../synthetic_data_generator.py ]; then
  echo "Running synthetic data generator..."
  python ../synthetic_data_generator.py || true
else
  echo "Warning: ../synthetic_data_generator.py not found; skipping generator run."
fi

# Deactivate the virtual environment
deactivate

echo "build.sh completed successfully."