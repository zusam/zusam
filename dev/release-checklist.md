# Release checklist

The `release-*` targets of the Makefile run `dev/release.py` with `uv`. They need `uv`, `git`, `gh`, `make`, `cpp`, and podman or docker. If podman is installed and you want docker, add `CONTAINER_PGRM=docker` to the command.

- [ ] Make sure that the `[Unreleased]` section of `CHANGELOG.md` has all the changes under `### Log` and a text under `### Remarks`.
- [ ] On the `next` branch, run `make release-prepare`. When the script asks, type the new version. You can also give it with `make release-prepare VERSION=X.Y.Z`.
  The script sets the version in `api/.env`, `app/package.json` and `app/package-lock.json`. It replaces `[Unreleased]` in `CHANGELOG.md` with the version and the date. Then it compiles the webapp and commits the result.
- [ ] Read the commit. Then run `make release-pr`.
  The script pushes `next` and opens a pull request against `master`. The title is the version. The description is the Log list of the changelog.
- [ ] When the CI passes, squash-merge the pull request on GitHub.
- [ ] Log in to docker.io, for example with `podman login docker.io`.
- [ ] Run `make release-finish`.
  The script shows the newest commit of `master` and the release notes, and asks before it starts. It tags this commit, pushes the tag and creates the GitHub release from the changelog.
  Then the script asks before it resets `next` to `master` and force-pushes `next`. The squash merge gives `master` a commit that `next` does not have, and the reset removes this difference.
  Last, the script builds the image from the tag and pushes `zusam/zusam:<version>` and `zusam/zusam:latest`.

If a command fails, fix the problem and run the command again. If the tag or the GitHub release exists, `make release-finish` skips that step. It always builds and pushes the image.

To rebuild the image of a release, for example on a new Alpine base image, run `make release-image VERSION=<version>`.
