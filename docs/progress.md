# Progress

## M0: Foundation

- [x] **1. Tools and repository setup:** prepare WSL and the repository so that every later phase starts from the same setup.
- [x] **2. Local services:** run everything the app depends on in containers, with one command.
- [ ] **3. Django project and user model:** create the backend with our own user model in the very first migration.
- [ ] **4. CI and the Docker image:** have GitHub check every push and build the backend image.
- [ ] **5. The `core` skeleton (queue, worker, scheduler):** build the shared base for background work, with no business features yet.
- [ ] **6. AWS account and safety limits:** open the account, set up cost alerts first, then earn the credits and run the day-1 checks that are already possible.
- [ ] **7. Terraform (permanent AWS resources):** describe the long-lived AWS resources as code.
- [ ] **8. React app foundation:** create the frontend and connect it to Django through a generated, typed API client.
- [ ] **9. Login with the local server:** build the full login, first in Django, then in React.
- [ ] **10. Login with real Cognito:** prove that the same code works with the real login service by changing only configuration.
- [ ] **11. Screen sketches and release 0.1.0:** sketch the main screens before M1, then close the milestone with the first release.
