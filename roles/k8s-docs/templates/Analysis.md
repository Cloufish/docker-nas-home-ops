# Hosting the Kubernetes docs locally

1. When I do `make container-serve`, the website gets hosted, but it uses over 5 GB of RAM. The plan is to generate static files and host them with Nginx or Apache.

   It runs this Hugo command:

   ```shell
   hugo server --buildDrafts --buildFuture --environment development --bind 0.0.0.0 --destination /tmp/public --cleanDestinationDir --noBuildLock
   ```

1. The `Makefile` has other targets, for example `build`. It gives this error:

   ```text
   hugo --cleanDestinationDir --minify --environment development
   Total in 3 ms
   Error: failed to load modules: module "docsy" not found in "/home/swarm/books/kubernetes/website/node_modules/docsy"; either add it as a Hugo Module or store it in "/home/swarm/books/kubernetes/website/node_modules".: module does not exist
   make: *** [Makefile:50: build] Error 1
   ```

   It seems the main focus is on the container runtime, however:

1. The `make container-build` command gives:

   ```shell
   "docker" run --rm --interactive --tty --read-only --mount type=bind,source=/home/swarm/books/kubernetes/website/.git,target=/src/.git,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/archetypes,target=/src/archetypes,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/assets,target=/src/assets,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/content,target=/src/content,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/data,target=/src/data,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/i18n,target=/src/i18n,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/layouts,target=/src/layouts,readonly --mount type=bind,source=/home/swarm/books/kubernetes/website/static,target=/src/static,readonly --mount type=tmpfs,destination=/tmp,tmpfs-mode=01777 --mount type=bind,source=/home/swarm/books/kubernetes/website/hugo.toml,target=/src/hugo.toml,readonly gcr.io/k8s-staging-sig-docs/k8s-website-hugo:v0.133.0-1b9242684415 \
           hugo --destination /tmp/public --cleanDestinationDir --buildDrafts --buildFuture --environment preview --noBuild
   ```

## TODO

1. [x] Composerize the `docker run` command. (The composerize tool failed to do it.)
1. [ ] Read the Hugo documentation to adjust this `docker run` command.
   - [ ] Map `/tmp/public/` to `website/public`.
   - [ ] Add a cron job that pulls the git repository and builds the static files into `/public/`.
   - [ ] Configure Nginx or Hugo itself to host these files.
1. Experiment with building the site with `make container-build`, then maybe host it with Nginx.

This is the first time I'm hosting a website locally, with the help of <https://gideonwolfe.com/posts/sysadmin/hugonginx/>.

I get this error when trying to run Nginx:

```text
░░ The job identifier is 2678.
Apr 14 12:42:08 swarm-lite nginx[630316]: 2025/04/14 12:42:08 [emerg] 630316#630316: "listen" directive is not allowed >
Apr 14 12:42:08 swarm-lite nginx[630316]: nginx: configuration file /etc/nginx/nginx.conf test failed
Apr 14 12:42:08 swarm-lite systemd[1]: nginx.service: Control process exited, code=exited, status=1/FAILURE
```
