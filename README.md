# ai-enhanced-learning-platform

## Setup

The setup script is for Linux (Ubuntu and Linux Mint). On Windows, run it in a WSL Ubuntu terminal and keep the code in the Linux file system, not under `/mnt/c`.

1. Install Docker: [Docker Desktop](https://docs.docker.com/desktop/features/wsl/) on Windows, [Docker Engine](https://docs.docker.com/engine/install/) on Linux.
2. Get the code and run the script:

   ```bash
   mkdir -p ~/code && cd ~/code  # optional: any folder in the Linux file system works
   git clone https://github.com/MajstorUgvej/ai-enhanced-learning-platform.git
   cd ai-enhanced-learning-platform
   ./setup.sh
   ```

3. Open a new terminal in the project folder and run `make up`.

The script installs the tools, connects the commit checks to Git, creates `.env` and checks that Docker works. It is safe to run again: it skips what is already there.

Run `make` to see all commands.

## Local services

`make up` starts everything the app depends on, in Docker. `make down` stops it.

| Service | Address | Stands in for |
| --- | --- | --- |
| PostgreSQL | `localhost:5432` | Amazon RDS |
| ElasticMQ (queues) | `localhost:9324`, web UI at <http://localhost:3000> | Amazon SQS |
| mock-oauth2-server (login) | <http://localhost:8080/default/debugger> (test page) | Amazon Cognito |
| Mailpit (email) | `localhost:1025` (SMTP), inbox at <http://localhost:8025> | Amazon SES |

`make down` keeps the database but deletes queue messages and emails. To erase the database too, run `docker compose down -v`.

## Documentation

- [Business rules](docs/business-rules.md): what the platform does, who may do what.
- [Changelog](CHANGELOG.md)

## License

MIT. See [LICENSE](LICENSE).
