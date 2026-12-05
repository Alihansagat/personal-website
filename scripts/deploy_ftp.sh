#!/usr/bin/env bash
# Upload the contents of site/ to InfinityFree htdocs/ over FTP.
# Usage: FTP_USER=if0_12345678 scripts/deploy_ftp.sh
# The password is asked interactively and is never stored in the repository,
# shell history or process list (it goes into a temporary netrc file, mode 600).
set -euo pipefail

FTP_HOST="${FTP_HOST:-ftpupload.net}"
FTP_USER="${FTP_USER:?Set FTP_USER (e.g. if0_12345678) — see InfinityFree control panel → FTP details}"
REMOTE_DIR="${REMOTE_DIR:-htdocs}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

python3 "$ROOT/src/build.py"
python3 "$ROOT/tests/check_site.py"

read -r -s -p "FTP password for $FTP_USER@$FTP_HOST: " FTP_PASS; echo
NETRC="$(mktemp)"; chmod 600 "$NETRC"
trap 'rm -f "$NETRC"' EXIT
printf 'machine %s login %s password %s\n' "$FTP_HOST" "$FTP_USER" "$FTP_PASS" > "$NETRC"
unset FTP_PASS

cd "$ROOT/site"
count=0
while IFS= read -r -d '' f; do
  rel="${f#./}"
  echo "↑ $rel"
  curl --silent --show-error --fail --ssl-reqd --netrc-file "$NETRC" --ftp-create-dirs \
       -T "$f" "ftp://$FTP_HOST/$REMOTE_DIR/$rel"
  count=$((count+1))
done < <(find . -type f ! -name '.DS_Store' -print0)
echo "Uploaded $count files to $FTP_HOST/$REMOTE_DIR"
