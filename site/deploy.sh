#!/usr/bin/env bash
# Deploy the static site to ktemata.org (Transip web hosting) over scp.
# Usage: site/deploy.sh [--no-build]
#
# Charts are regenerated first, so the published numbers are always the model's current
# output. Pass --no-build to deploy the files exactly as they are on disk.
#
# Auth is the local SSH key, registered for this package in the Transip control panel
# (Shared Hosting > Site > SFTP/SSH > + Add key). A key copied into ~/.ssh/authorized_keys
# on the host does nothing: that home is owned by another uid and is group-writable, so
# sshd's StrictModes rejects the file before reading it.
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
remote=${REMOTE:-ktemataorg@ktemat.ssh.transip.me:www/}
host=${remote%%:*}
dest=${remote#*:}

build=1
for arg in "$@"; do
  case $arg in
    --no-build) build=0 ;;
    -h|--help)  sed -n '2,4p' "$0"; exit 0 ;;
    *) echo "deploy: unknown option $arg" >&2; exit 2 ;;
  esac
done

if (( build )); then
  "$here/build.sh"
fi

# Never prompt: a rejected key must fail here, before a multi-minute upload.
ssh_opts=(-o BatchMode=yes -o NumberOfPasswordPrompts=0 -o ConnectTimeout=10)
if ! ssh "${ssh_opts[@]}" "$host" true; then
  echo "deploy: key auth to $host failed; register $HOME/.ssh/id_ed25519.pub in the" >&2
  echo "        Transip control panel under SFTP/SSH" >&2
  exit 1
fi
scp_cmd=(scp "${ssh_opts[@]}")
ssh_cmd=(ssh "${ssh_opts[@]}")

# scp only adds/overwrites; remove files on the host if you delete one here.
"${scp_cmd[@]}" "$here"/*.html "$here/style.css" "$here/logo.svg" "$remote"

# The image tree is the large transfer and the one a slow link drops; retry it rather
# than leaving a half-updated site behind.
tries=0
until "${scp_cmd[@]}" -r "$here/img" "$remote"; do
  tries=$((tries + 1))
  if (( tries >= 3 )); then
    echo "deploy: image upload failed 3 times" >&2
    exit 1
  fi
  echo "deploy: image upload failed, retry $tries/3" >&2
  sleep 2
done

# scp can exit 0 on a partial tree; confirm the host holds every plate.
want=$(find "$here/img/conservation" -name '*.jpg' | wc -l | tr -d ' ')
have=$("${ssh_cmd[@]}" "$host" "find $dest/img/conservation -name '*.jpg' | wc -l" |
       tr -d '[:space:]')
if [[ $have != "$want" ]]; then
  echo "deploy: host has $have plates, local has $want" >&2
  exit 1
fi

echo "deployed to $remote ($have plates)"
