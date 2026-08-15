#!/bin/sh
printf '\033c\033]0;%s\a' Astero
base_path="$(dirname "$(realpath "$0")")"
"$base_path/Astero.x86_64" "$@"
