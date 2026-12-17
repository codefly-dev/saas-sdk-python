#!/usr/bin/env bash
# Regenerate src/saas_sdk/_gen from the accounts proto.
#
# Usage: scripts/generate.sh <module-platform-host>/module/services/accounts/proto [<codefly-dev/core>/proto]
#
# Usage: scripts/generate.sh --platform-admin <platform-admin-host>/module/services/accounts/proto
#
# The bindings deliberately embed only the accounts protos this SDK exposes: the
# custom options (buf.validate, saas.policy) and their shared descriptors, plus
# the google.api HTTP and codefly.runnable annotations, are stripped, so this SDK
# never registers a shared proto into the global descriptor pool (which would collide with a
# sibling saas SDK). The google.protobuf well-known types stay runtime types.
# See scripts/strip_options.py.
set -euo pipefail
mode=accounts
if [[ ${1:-} == --platform-admin ]]; then
  mode=platform-admin
  shift
fi
proto_dir="$(cd "$1" && pwd)"
repo_root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

# datasource.proto reads its sync state from saas.jobs.v1 (JobState,
# JobExecutionReference), so that file is a real message dependency and is
# generated alongside, not stripped.
protos=(
  saas/jobs/v1/jobs.proto
  saas/accounts/v1/datasource.proto
  saas/accounts/v1/work_contexts.proto
)

# Platform administration is generated against its own recorded Host release.
# Keep the existing accounts facades on the release their consumers speak.
if [[ $mode == platform-admin ]]; then
  protos=(
    host/installation/v1/installation.proto
    saas/accounts/v1/accessible_scopes.proto
    saas/accounts/v1/authorization.proto
    saas/accounts/v1/common.proto
    saas/accounts/v1/installations.proto
    saas/accounts/v1/platform_admin.proto
    saas/accounts/v1/solution_registry.proto
    saas/events/v1/operations.proto
    saas/jobs/v1/jobs.proto
  )
fi

# buf resolves --path relative to the working directory, so build from inside
# the proto module.
paths=()
for proto in "${protos[@]}"; do paths+=(--path "$proto"); done
(cd "$proto_dir" && buf build . "${paths[@]}" -o "$tmp/image.binpb")
python3 "$repo_root/scripts/strip_options.py" "$tmp/image.binpb" "$tmp/stripped.binpb" "${protos[@]}"
buf generate --template "$repo_root/buf.gen.yaml" "$tmp/stripped.binpb" -o "$tmp/out"

for proto in "${protos[@]}"; do
  base="$(basename "$proto" .proto)"
  # strip_options.py moves a proto another proto imports under saas_sdk/_gen/.
  dir="$(dirname "$proto")"
  [ -f "$tmp/out/${dir}/${base}_pb2.py" ] || dir="saas_sdk/_gen"
  if [[ $mode == platform-admin && $proto == saas/jobs/v1/jobs.proto ]]; then
    # Both service families import these symbols in the same descriptor pool.
    cmp "$tmp/out/${dir}/${base}_pb2.py" "$repo_root/src/saas_sdk/_gen/${base}_pb2.py"
    cmp "$tmp/out/${dir}/${base}_pb2.pyi" "$repo_root/src/saas_sdk/_gen/${base}_pb2.pyi"
    continue
  fi
  cp "$tmp/out/${dir}/${base}_pb2.py"  "$repo_root/src/saas_sdk/_gen/${base}_pb2.py"
  cp "$tmp/out/${dir}/${base}_pb2.pyi" "$repo_root/src/saas_sdk/_gen/${base}_pb2.pyi"
done
# The Work Context a verifier reads is core's message, not the host's: the
# payload of every token the host mints is a codefly.base.v0.WorkContextV1
# (protobuf), so its bindings are generated from core's proto module at the
# version this SDK verifies against (second argument, the `proto/` directory
# of codefly-dev/core; its buf.validate options are stripped like the rest).
core_proto_dir="${2:-}"
if [ -n "$core_proto_dir" ]; then
  core_proto_dir="$(cd "$core_proto_dir" && pwd)"
  core=codefly/base/v0/work_context.proto
  (cd "$core_proto_dir" && buf build . --path "$core" -o "$tmp/core.binpb")
  python3 "$repo_root/scripts/strip_options.py" "$tmp/core.binpb" "$tmp/core-stripped.binpb" "$core"
  buf generate --template "$repo_root/buf.gen.yaml" "$tmp/core-stripped.binpb" -o "$tmp/core-out"
  cp "$tmp/core-out/codefly/base/v0/work_context_pb2.py"  "$repo_root/src/saas_sdk/_gen/work_context_pb2.py"
  cp "$tmp/core-out/codefly/base/v0/work_context_pb2.pyi" "$repo_root/src/saas_sdk/_gen/work_context_pb2.pyi"
  echo "regenerated src/saas_sdk/_gen/work_context_pb2 from core's $core"
fi
echo "regenerated src/saas_sdk/_gen from ${#protos[@]} proto(s)"
