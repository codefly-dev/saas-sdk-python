#!/usr/bin/env bash
# Publish one wheel from a release checkout after the environment resolved its namespace.
set -euo pipefail
namespace=${1:?expected environment-resolved OCI namespace}
tag=${2:?expected SDK release tag}
dist=${3:?expected wheel directory}
source_url=${4:?expected source repository URL}
revision=${5:?expected tagged source commit}
[[ $source_url =~ ^https://[A-Za-z0-9.-]+/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$ ]] || { echo "invalid source URL" >&2; exit 1; }
[[ $revision =~ ^[a-f0-9]{40}$ ]] || { echo "expected full tagged commit SHA" >&2; exit 1; }
cd "$dist"
shopt -s nullglob
wheels=(*.whl)
[[ ${#wheels[@]} == 1 ]] || { echo "expected exactly one wheel" >&2; exit 1; }
wheel=${wheels[0]}
name=$(python - "$wheel" "$tag" "$namespace" <<'PY'
import re
import sys
import zipfile
from email.parser import BytesParser

wheel, tag, namespace = sys.argv[1:]
host, sep, path = namespace.partition("/")
if not sep or not re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?::[0-9]{1,5})?", host):
    sys.exit("invalid OCI registry hostname")
if ":" in host and not 0 < int(host.rsplit(":", 1)[1]) <= 65535:
    sys.exit("invalid OCI registry port")
if any(not re.fullmatch(r"[a-z0-9]+(?:(?:[.]|_{1,2}|-+)[a-z0-9]+)*", part) for part in path.split("/")):
    sys.exit("invalid OCI namespace")
with zipfile.ZipFile(wheel) as archive:
    [entry] = [p for p in archive.namelist() if p.endswith(".dist-info/METADATA")]
    meta = BytesParser().parsebytes(archive.read(entry))
if tag != "v" + meta["Version"] or not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
    sys.exit("SDK tag must match the built wheel version")
if not re.fullmatch(r"[A-Za-z0-9]+(?:[-_.]+[A-Za-z0-9]+)*", meta["Name"]):
    sys.exit("invalid project name in wheel")
print(re.sub(r"[-_.]+", "-", meta["Name"]).lower())
PY
)
repository="$namespace/$name"
ref="$repository:${tag#v}"
media=application/vnd.python.wheel.v1+zip
artifact=application/vnd.python.wheel.v1
# Ask the registry for the tag. A missing manifest is the only safe first publication.
if oras manifest fetch "$ref" > /dev/null 2>lookup.err; then
    echo "Verifying existing $ref" >&2
elif grep -Eq 'MANIFEST_UNKNOWN|NAME_UNKNOWN|manifest unknown|name unknown|: not found($|:)' lookup.err; then
    oras push --artifact-type "$artifact" \
        --annotation "org.opencontainers.image.source=$source_url" \
        --annotation "org.opencontainers.image.revision=$revision" "$ref" "$wheel:$media"
else
    cat lookup.err >&2
    exit 1
fi
digest=$(oras resolve "$ref")
[[ $digest =~ ^sha256:[a-f0-9]{64}$ ]]
manifest=$(oras manifest fetch "$repository@$digest")
sha=$(python - "$wheel" <<'PY'
import hashlib, pathlib, sys
print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())
PY
)
jq -e --arg source "$source_url" --arg revision "$revision" --arg media "$media" --arg artifact "$artifact" --arg file "$wheel" --arg hash "sha256:$sha" '
    .annotations["org.opencontainers.image.source"] == $source and
    .annotations["org.opencontainers.image.revision"] == $revision and
    .artifactType == $artifact and (.layers | length == 1) and
    (.layers[0] | .mediaType == $media and .digest == $hash and .annotations["org.opencontainers.image.title"] == $file)
' <<<"$manifest" >/dev/null
mkdir -p verified
oras pull --output verified "$repository@$digest"
cmp "$wheel" "verified/$wheel"
printf 'Verified %s@%s %s sha256:%s\n' "$repository" "$digest" "$wheel" "$sha"
