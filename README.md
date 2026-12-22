# ai-enhanced-learning-platform

## Setup

Works on Ubuntu (including WSL2) and Linux Mint. On Windows, run everything inside WSL2 and keep the code in the Linux file system, not under `/mnt/c`.

1. Install Docker: [Docker Desktop](https://docs.docker.com/desktop/features/wsl/) on Windows, [Docker Engine](https://docs.docker.com/engine/install/) on Linux.
2. Install the tools, then open a new terminal:

   ```bash
   sudo apt update && sudo apt install git make curl
   curl -LsSf https://astral.sh/uv/install.sh | sh
   curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.42.0/install.sh | bash
   ```

3. Get the code and prepare it:

   ```bash
   mkdir -p ~/code && cd ~/code
   git clone https://github.com/MajstorUgvej/ai-enhanced-learning-platform.git
   cd ai-enhanced-learning-platform
   uv python install
   nvm install
   uv tool install pre-commit
   make setup
   ```

Run `make` to see all commands.

## Documentation

- [Business rules](docs/business-rules.md): what the platform does, who may do what.
- [Changelog](CHANGELOG.md)

## License

MIT. See [LICENSE](LICENSE).
