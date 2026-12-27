# ai-enhanced-learning-platform

[![CI](https://github.com/MajstorUgvej/ai-enhanced-learning-platform/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/MajstorUgvej/ai-enhanced-learning-platform/actions/workflows/ci.yml?query=branch%3Adevelop)

A learning platform for university courses with open-question tests. AI drafts questions from the course material and suggests a grade with feedback for every answer. Teachers approve everything before students see it.

**Status:** in development.

## For developers

### Setup

The setup script is for Linux (Ubuntu and Linux Mint). On Windows, run it in a WSL Ubuntu terminal and keep the code in the Linux file system, not under `/mnt/c`.

1. Install Docker: [Docker Desktop](https://docs.docker.com/desktop/features/wsl/) on Windows, [Docker Engine](https://docs.docker.com/engine/install/) on Linux.
2. Get the code and run the script:

   ```bash
   mkdir -p ~/code && cd ~/code  # optional: any folder in the Linux file system works
   git clone https://github.com/MajstorUgvej/ai-enhanced-learning-platform.git
   cd ai-enhanced-learning-platform
   ./setup.sh
   ```

3. Open a new terminal in the project folder, then start the services, create the database tables and add sample data:

   ```bash
   make up
   make migrate
   make seed
   ```

The script installs the tools and the backend packages, connects the commit checks to Git, creates `.env` and checks that Docker works. It is safe to run again: it skips what is already there.

After pulling new code, run `./setup.sh`. The script names any variables your `.env` is missing and what to run next.

Run `make` to see all commands.

### Running the app

With the services running (`make up`), `make dev` starts Django. The admin panel is at <http://localhost:8000/admin/>; log in as `admin@example.com` with the password from `DEMO_ADMIN_PASSWORD` in `.env`. `make seed` uses that password only when it creates the account; later, change it in the admin panel.

`make test` runs the backend tests on a separate temporary database.

GitHub checks every push: code style and secrets (`lint`), tests (`test`) and the Docker image (`image`). A pull request can be merged only when all checks are green.

### Local services

`make up` starts everything the app depends on, in Docker. `make down` stops it.

| Service | Address | Stands in for |
| --- | --- | --- |
| PostgreSQL | `localhost:5432` | Amazon RDS |
| ElasticMQ (queues) | `localhost:9324`, web UI at <http://localhost:3000> | Amazon SQS |
| mock-oauth2-server (login) | <http://localhost:8080/default/debugger> (test page) | Amazon Cognito |
| Mailpit (email) | `localhost:1025` (SMTP), inbox at <http://localhost:8025> | Amazon SES |

`make down` keeps the database but deletes queue messages and emails. To erase the database too, run `make wipe`; then repeat step 3 of the setup.

### Documentation

- [Business rules](docs/business-rules.md): what the platform does, who may do what.
- [Changelog](CHANGELOG.md)

## License

MIT. See [LICENSE](LICENSE).
