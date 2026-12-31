#!/usr/bin/with-contenv bash
# shellcheck shell=bash
# docker stack deploy can't set a tmpfs mode or owner, so Swarm mounts the
# transcode tmpfs as root:root 0755 and Jellyfin (abc) can't write to it.
# linuxserver runs this as root before Jellyfin starts.
chown abc:abc /config/cache/transcodes
