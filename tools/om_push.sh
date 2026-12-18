#!/data/data/com.termux/files/usr/bin/bash
# Publishes the Oman (OM) content. Touches only om-* files, OM entries of index.json, OM in school_years.json
# and version.json. manifest.json / packs/ are rebuilt by the bot. Run from the repo root:
#   bash tools/om_push.sh "OM: Mathematics grade 9"
set -e
USERNAME="mahyary486-cpu"
REPO="lernova-content"
MSG="${1:-OM: content update}"
BR=$(git rev-parse --abbrev-ref HEAD)
git config user.name  >/dev/null 2>&1 || git config user.name  "$USERNAME"
git config user.email >/dev/null 2>&1 || git config user.email "$USERNAME@users.noreply.github.com"
read -rsp "GitHub token: " TOKEN; echo
URL="https://$USERNAME:$TOKEN@github.com/$USERNAME/$REPO.git"
python3 tools/om_index.py
python3 tools/bump_version.py
git add banks/om-* summaries/om-* details/om-* figures/om-* index.json school_years.json version.json tools/om_*
git commit -m "$MSG" || echo "Nothing new to commit."
for i in 1 2 3 4 5; do
  if ! git pull --rebase origin "$BR"; then
    git checkout --ours index.json version.json school_years.json 2>/dev/null || true
    git add index.json version.json school_years.json
    GIT_EDITOR=true git rebase --continue || { echo "Unexpected conflict. Run: git rebase --abort"; unset TOKEN; exit 1; }
    python3 tools/om_index.py; git add index.json school_years.json; git commit --amend --no-edit -q || true
  fi
  python3 tools/check_countries.py || { unset TOKEN; exit 1; }
  if git push "$URL" "HEAD:$BR"; then echo "PUSHED"; unset TOKEN; exit 0; fi
  echo "Push rejected (the bot or another account pushed first). Retry $i/5 ..."
done
unset TOKEN; echo "Could not push after 5 tries."; exit 1
