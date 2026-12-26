#!/usr/bin/env bash
# Puts the finished site (./dist) on the gh-pages branch, as one new commit on top of the last. No force-push.
# Usage, from the top of the repo, after a build: bash tools/deploy.sh
set -euo pipefail
[ -f dist/index.html ] || { echo "There is no dist/index.html. Run npm run build first."; exit 1; }
touch dist/.nojekyll # or GitHub hides everything that starts with _
export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u) # a spare index, so your own staged changes are left alone
git --work-tree=dist add --all --force .
tree=$(git write-tree); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
if git fetch -q origin gh-pages 2>/dev/null; then
  parent=$(git rev-parse FETCH_HEAD)
  [ "$(git rev-parse "$parent^{tree}")" != "$tree" ] || { echo "Already live, nothing to do"; exit 0; }
  commit=$(git commit-tree "$tree" -p "$parent" -m "Site from $(git rev-parse --short HEAD)")
else
  commit=$(git commit-tree "$tree" -m "Site from $(git rev-parse --short HEAD)")
fi
git push origin "$commit:refs/heads/gh-pages"
