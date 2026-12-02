# Source this before running anything: keeps every cache inside the project folder.
_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export HF_HOME="$_ROOT/.cache/hf" TORCH_HOME="$_ROOT/.cache/torch" XDG_CACHE_HOME="$_ROOT/.cache/xdg"
export UV_CACHE_DIR="$_ROOT/.cache/uv" UV_PYTHON_INSTALL_DIR="$_ROOT/.cache/python" PIP_CACHE_DIR="$_ROOT/.cache/pip"
export UV_LINK_MODE=hardlink NUMBA_CACHE_DIR="$_ROOT/.cache/numba" MPLCONFIGDIR="$_ROOT/.cache/mpl" HF_HUB_DISABLE_XET=1 HF_HUB_DISABLE_TELEMETRY=1 WANDB_MODE=disabled
export PYTHONPATH="$_ROOT/src"
[ -f "$_ROOT/.venv/bin/activate" ] && source "$_ROOT/.venv/bin/activate"
export PATH="$PATH:$_ROOT/.tools/bin"
