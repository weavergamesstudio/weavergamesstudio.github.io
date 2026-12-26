#!/bin/bash
# Build the site as GitHub Pages would and check its links; prints one
# CHECK line. Needs `gem install jekyll -v 3.10.0 kramdown-parser-gfm webrick`.
set -u
cd "$(dirname "$0")/.."
if ! jekyll build --quiet > /tmp/wg-site-build.log 2>&1; then
  echo "CHECK result=fail jekyll build failed (see /tmp/wg-site-build.log)"; exit 1
fi
python3 tools/check_links.py _site
