#!/bin/sh
# Set the output "version" to the release tag on this commit when its image is not published yet.
# A later run on the same commit therefore finishes an incomplete release and never replaces an image.
set -eu

version=$(git tag --points-at HEAD | grep -E '^[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -n 1)
if [ -z "$version" ]; then
  echo "::notice::No image to publish: this commit has no release tag. The semantic-release log says why."
  exit 0
fi

# semantic-release pushes the tag first and does not come back for a GitHub release that failed.
gh release view "$version" --repo "$GITHUB_REPOSITORY" >/dev/null 2>&1 ||
  gh release create "$version" --repo "$GITHUB_REPOSITORY" --verify-tag --title "$version" --generate-notes

token=$(curl -fsS --retry 3 "https://ghcr.io/token?scope=repository:$GITHUB_REPOSITORY:pull" | jq -r .token)
status=$(curl -sS --retry 3 -o /dev/null -w '%{http_code}' \
  -H "Authorization: Bearer $token" \
  -H 'Accept: application/vnd.oci.image.index.v1+json' \
  "https://ghcr.io/v2/$GITHUB_REPOSITORY/manifests/$version")
case $status in
  200) echo "::notice::The image $version is already published, so it is not built again." ;;
  404) echo "version=$version" >>"$GITHUB_OUTPUT" ;;
  *)
    echo "::error::GHCR answered $status for the image $version. Re-run this job to check again."
    exit 1
    ;;
esac
