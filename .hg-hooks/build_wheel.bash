#!/usr/bin/env bash

MYAPP_VENV="$HOME/venvs/flask-myapp-venv"
OUTPUT_DIR="$HOME/projects/flask-myapp/dist"
UPLOAD_DIR="$HOME/Public"
HG_TAG="$1"

if [[ ! -d "$MYAPP_VENV" ]]; then
    echo "Error: Virtual environment '$MYAPP_VENV' not found."
    exit 1
fi

echo "Activating virtual environment..."
source "$MYAPP_VENV/bin/activate"

# The $? variable holds the exit status of the last command.
# A value of 0 indicates success.
if [[ $? -ne 0 ]]; then
    echo "Error: Failed to activate virtual environment."
    exit 1
fi

rm "$OUTPUT_DIR"/*.whl

cd "$HOME/projects/flask-myapp"
export SETUPTOOLS_SCM_PRETEND_VERSION=$HG_TAG
python3 -m build -o "$OUTPUT_DIR"
deactivate
echo "Build process complete."

# Find the newly created wheel file in the 'dist' directory.
# shopt -s nullglob
# WHEEL_FILE=("$OUTPUT_DIR"/*.whl)

# if [[ -f "${WHEEL_FILE[0]}" ]]; then
#   # Change the permissions of the wheel file.
#   # Adjust permissions (e.g., 664, 755) as needed.
#   chmod 644 "${WHEEL_FILE[0]}"
#   echo "Permissions for ${WHEEL_FILE[0]} have been changed to 644."
#   mv "${WHEEL_FILE[0]}" "$UPLOAD_DIR"
# else
#   echo "Error: No wheel file found in the $OUTPUT_DIR directory."
#   exit 1
# fi
