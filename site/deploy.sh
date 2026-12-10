#!/usr/bin/env bash
# Deploy the static site to ktemata.org (Transip web hosting) over scp.
# Usage: site/deploy.sh [--no-build] [--key]
#
# Charts are regenerated first, so the published numbers are always the model's current
# output. Pass --no-build to deploy the files exactly as they are on disk.
#
# Auth: the Transip account has no authorized_keys entry for the local key, so the
# password in the untracked site/passwd (override: SSHPASS_FILE) is fed to sshpass.
# --key, or DEPLOY_AUTH=key, uses key/agent auth instead.
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
remote=${REMOTE:-ktemataorg@ktemat.ssh.transip.me:www/}
host=${remote%%:*}
dest=${remote#*:}

build=1
for arg in "$@"; do
  case $arg in
    --no-build) build=0 ;;
    --key)      DEPLOY_AUTH=key ;;
    -h|--help)  sed -n '2,4p' "$0"; exit 0 ;;
    *) echo "deploy: unknown option $arg" >&2; exit 2 ;;
  esac
done

if (( build )); then
  "$here/build.sh"
fi

if [[ ${DEPLOY_AUTH:-password} == key ]]; then
  scp_cmd=(scp)
  ssh_cmd=(ssh)
else
  pwfile=${SSHPASS_FILE:-$here/passwd}
  [[ -s $pwfile ]] || { echo "deploy: no password file at $pwfile" >&2; exit 1; }
  command -v sshpass >/dev/null || {
    echo "deploy: sshpass not installed (brew install sshpass)" >&2; exit 1; }
  # Offer the password only; the local key is rejected by this host and costs a round trip.
  auth_opts=(-o PreferredAuthentications=password -o PubkeyAuthentication=no
             -o NumberOfPasswordPrompts=1)
  scp_cmd=(sshpass -f "$pwfile" scp "${auth_opts[@]}")
  ssh_cmd=(sshpass -f "$pwfile" ssh "${auth_opts[@]}")
fi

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
