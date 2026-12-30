#!/usr/bin/env bash
# Downloads the pinned CMS build and checks it before it is served from /admin.
# To upgrade: change VERSION and SHA512 (npm view @sveltia/cms@X dist.integrity),
# and the version in static/admin/index.html.
set -euo pipefail
VERSION="5.12.0"
SHA512="1JCZ2VanPN3U6BPu3btgKiERUcFhu23vXJkwMKdV+o7HRjLZT0JDlNay+TmzbfXLgrT3PVZjaTq7J/AGzm44bw=="
cd "$(dirname "$0")/.."
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
curl -fsSL --proto '=https' -o "$tmp/cms.tgz" "https://registry.npmjs.org/@sveltia/cms/-/cms-$VERSION.tgz"
got="$(openssl dgst -sha512 -binary "$tmp/cms.tgz" | base64 -w0)"
[ "$got" = "$SHA512" ] || { echo "CMS checksum mismatch" >&2; exit 1; }
tar -xzf "$tmp/cms.tgz" -C "$tmp" --no-same-owner package/dist package/LICENSE.txt
find "$tmp/package" -name '*.map' -delete
rm -f "$tmp/package/dist/sveltia-cms.mjs"
dest="static/admin/vendor/@sveltia/cms@$VERSION"
rm -rf static/admin/vendor; mkdir -p "$dest"
cp -R "$tmp/package/dist" "$tmp/package/LICENSE.txt" "$dest/"
