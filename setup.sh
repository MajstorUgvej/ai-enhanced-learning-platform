#!/usr/bin/env bash
# Prepares a PC for this project. Safe to run again: it skips what is already there.
set -eo pipefail

NVM_VERSION="v0.42.0"

step() { printf '\n==> %s\n' "$1"; }
fail() { printf '\nERROR: %s\n' "$1" >&2; exit 1; }

cd "$(dirname "${BASH_SOURCE[0]}")"

command -v apt-get >/dev/null || fail "This script needs Ubuntu or a system based on it, such as Linux Mint."
[ "$(id -u)" -ne 0 ] || fail "Run this script without sudo. It asks for your password when needed."
case "$PWD" in
  /mnt/[a-z]/*) fail "The project is on the Windows drive. Clone it into the Linux file system, for example ~/code." ;;
esac

step "Basic tools"
missing=()
for tool in make curl; do
  command -v "$tool" >/dev/null || missing+=("$tool")
done
if [ "${#missing[@]}" -gt 0 ]; then
  sudo apt-get update
  sudo apt-get install -y "${missing[@]}"
else
  echo "Already installed"
fi

step "uv and Python $(cat .python-version)"
export PATH="$HOME/.local/bin:$PATH"
command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
uv python install

step "Backend packages"
uv sync --project backend --locked

step "nvm and Node.js $(cat .nvmrc)"
export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"
if [ ! -s "$NVM_DIR/nvm.sh" ]; then
  mkdir -p "$NVM_DIR"
  curl -fsSL "https://raw.githubusercontent.com/nvm-sh/nvm/$NVM_VERSION/install.sh" | bash
fi
# shellcheck source=/dev/null
. "$NVM_DIR/nvm.sh" --no-use
nvm use >/dev/null 2>&1 || nvm install || fail "Node.js could not be installed."
echo "Node.js $(node --version) is ready"

step "Commit checks"
command -v pre-commit >/dev/null || uv tool install pre-commit
make setup

step "Settings"
if [ -f .env ]; then
  echo ".env already exists, not changed"
  while IFS='=' read -r name _; do
    grep -q "^$name=" .env || echo "Missing in .env: $name (copy the line from .env.example)"
  done < <(grep -E '^[A-Z0-9_]+=' .env.example)
else
  cp .env.example .env
  echo "Created .env from .env.example"
fi

step "Docker"
if docker info >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then
  echo "Docker works"
else
  fail "Everything else is ready, but Docker doesn't work here.
  - WSL: install and start Docker Desktop, then turn on your distro in
    Settings > Resources > WSL integration.
    https://docs.docker.com/desktop/features/wsl/
  - Linux: install Docker Engine, then allow your user to run it.
    https://docs.docker.com/engine/install/
    https://docs.docker.com/engine/install/linux-postinstall/
Then run this script again."
fi

step "Done. Open a new terminal, then run: make up, make migrate, then make seed"
