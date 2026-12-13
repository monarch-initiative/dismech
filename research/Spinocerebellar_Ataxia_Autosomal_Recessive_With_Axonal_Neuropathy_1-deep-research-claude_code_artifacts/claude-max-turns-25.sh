#!/bin/sh
# Turn-bound shim for the deep-research-client claude_code provider.
# The CLI's --param cannot carry the list-valued extra_args, so this passes
# --max-turns 25 to print-mode runs only; every other call is unchanged.
for a in "$@"; do
  if [ "$a" = "--print" ] || [ "$a" = "-p" ]; then
    exec /opt/node22/bin/claude "$@" --max-turns 25
  fi
done
exec /opt/node22/bin/claude "$@"
