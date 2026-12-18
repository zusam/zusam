#!/bin/sh

set -xe

# Give the mounted repository to the host user. Under rootless podman, chown
# fails on a file whose owner the container cannot map, for example a file of
# the host root user. Such a file must not prevent the shell from starting.
if ! chown -R "$UID:$GID" /zusam /etc/s6.d /etc/nginx /etc/php85; then
  echo "The files above keep their owner. To fix them, use sudo on the host." >&2
fi
su-exec "$UID:$GID" /bin/bash
