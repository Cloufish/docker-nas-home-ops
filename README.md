# TODO

- [ ] Add Dependabot
- [ ] Switch to Docker instead of Docker Swarm
- [ ] Don't use image variables

## Before your first commit

Commits are checked for secrets before they leave the PC. Set it up once in each clone, also in WSL:

```shell
pipx install pre-commit
pre-commit install
```

CI repeats the check. New credentials go into `secrets.yml` with `ansible-vault edit secrets.yml`, and templates use them as `{{NAME}}`.
