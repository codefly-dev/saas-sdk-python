from google.protobuf import empty_pb2 as _empty_pb2
from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from saas_sdk._gen import accessible_scopes_pb2 as _accessible_scopes_pb2
from saas_sdk._gen import common_pb2 as _common_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateRoleRequest(_message.Message):
    __slots__ = ("name", "description", "permissions", "org_id")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    name: str
    description: str
    permissions: _containers.RepeatedCompositeFieldContainer[_common_pb2.Permission]
    org_id: str
    def __init__(self, name: _Optional[str] = ..., description: _Optional[str] = ..., permissions: _Optional[_Iterable[_Union[_common_pb2.Permission, _Mapping]]] = ..., org_id: _Optional[str] = ...) -> None: ...

class CreateRoleResponse(_message.Message):
    __slots__ = ("role",)
    ROLE_FIELD_NUMBER: _ClassVar[int]
    role: _common_pb2.Role
    def __init__(self, role: _Optional[_Union[_common_pb2.Role, _Mapping]] = ...) -> None: ...

class ListRolesRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class ListRolesResponse(_message.Message):
    __slots__ = ("roles",)
    ROLES_FIELD_NUMBER: _ClassVar[int]
    roles: _containers.RepeatedCompositeFieldContainer[_common_pb2.Role]
    def __init__(self, roles: _Optional[_Iterable[_Union[_common_pb2.Role, _Mapping]]] = ...) -> None: ...

class DeleteRoleRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class UpdateRoleRequest(_message.Message):
    __slots__ = ("id", "description", "permissions", "org_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    description: str
    permissions: _containers.RepeatedCompositeFieldContainer[_common_pb2.Permission]
    org_id: str
    def __init__(self, id: _Optional[str] = ..., description: _Optional[str] = ..., permissions: _Optional[_Iterable[_Union[_common_pb2.Permission, _Mapping]]] = ..., org_id: _Optional[str] = ...) -> None: ...

class UpdateRoleResponse(_message.Message):
    __slots__ = ("role",)
    ROLE_FIELD_NUMBER: _ClassVar[int]
    role: _common_pb2.Role
    def __init__(self, role: _Optional[_Union[_common_pb2.Role, _Mapping]] = ...) -> None: ...

class AssignRoleRequest(_message.Message):
    __slots__ = ("subject_id", "subject_kind", "role_id", "org_id", "scope")
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    role_id: str
    org_id: str
    scope: str
    def __init__(self, subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., role_id: _Optional[str] = ..., org_id: _Optional[str] = ..., scope: _Optional[str] = ...) -> None: ...

class AssignRoleResponse(_message.Message):
    __slots__ = ("assignment",)
    ASSIGNMENT_FIELD_NUMBER: _ClassVar[int]
    assignment: _common_pb2.RoleAssignment
    def __init__(self, assignment: _Optional[_Union[_common_pb2.RoleAssignment, _Mapping]] = ...) -> None: ...

class RevokeRoleRequest(_message.Message):
    __slots__ = ("subject_id", "role_id", "org_id", "scope")
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    subject_id: str
    role_id: str
    org_id: str
    scope: str
    def __init__(self, subject_id: _Optional[str] = ..., role_id: _Optional[str] = ..., org_id: _Optional[str] = ..., scope: _Optional[str] = ...) -> None: ...

class ListRoleAssignmentsRequest(_message.Message):
    __slots__ = ("org_id", "subject_id", "subject_kind")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    def __init__(self, org_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ...) -> None: ...

class ListRoleAssignmentsResponse(_message.Message):
    __slots__ = ("assignments",)
    ASSIGNMENTS_FIELD_NUMBER: _ClassVar[int]
    assignments: _containers.RepeatedCompositeFieldContainer[_common_pb2.RoleAssignment]
    def __init__(self, assignments: _Optional[_Iterable[_Union[_common_pb2.RoleAssignment, _Mapping]]] = ...) -> None: ...

class CheckPermissionRequest(_message.Message):
    __slots__ = ("subject_id", "subject_kind", "resource", "action", "org_id", "scope")
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    resource: str
    action: str
    org_id: str
    scope: str
    def __init__(self, subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., resource: _Optional[str] = ..., action: _Optional[str] = ..., org_id: _Optional[str] = ..., scope: _Optional[str] = ...) -> None: ...

class CheckPermissionResponse(_message.Message):
    __slots__ = ("allowed", "reason")
    ALLOWED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    allowed: bool
    reason: str
    def __init__(self, allowed: bool = ..., reason: _Optional[str] = ...) -> None: ...

class ExplainPermissionRequest(_message.Message):
    __slots__ = ("org_id", "subject_id", "subject_kind", "resource", "action", "scope")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    resource: str
    action: str
    scope: str
    def __init__(self, org_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., resource: _Optional[str] = ..., action: _Optional[str] = ..., scope: _Optional[str] = ...) -> None: ...

class ExplainPermissionResponse(_message.Message):
    __slots__ = ("allowed", "reason", "granting_scopes")
    ALLOWED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    GRANTING_SCOPES_FIELD_NUMBER: _ClassVar[int]
    allowed: bool
    reason: str
    granting_scopes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, allowed: bool = ..., reason: _Optional[str] = ..., granting_scopes: _Optional[_Iterable[str]] = ...) -> None: ...

class DecideRequest(_message.Message):
    __slots__ = ("principal_id", "action", "resource", "resource_id", "org_id", "context", "risk_level", "delegation_proof", "declared_permissions")
    PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    RISK_LEVEL_FIELD_NUMBER: _ClassVar[int]
    DELEGATION_PROOF_FIELD_NUMBER: _ClassVar[int]
    DECLARED_PERMISSIONS_FIELD_NUMBER: _ClassVar[int]
    principal_id: str
    action: str
    resource: str
    resource_id: str
    org_id: str
    context: _struct_pb2.Struct
    risk_level: str
    delegation_proof: bytes
    declared_permissions: _containers.RepeatedCompositeFieldContainer[_common_pb2.Permission]
    def __init__(self, principal_id: _Optional[str] = ..., action: _Optional[str] = ..., resource: _Optional[str] = ..., resource_id: _Optional[str] = ..., org_id: _Optional[str] = ..., context: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., risk_level: _Optional[str] = ..., delegation_proof: _Optional[bytes] = ..., declared_permissions: _Optional[_Iterable[_Union[_common_pb2.Permission, _Mapping]]] = ...) -> None: ...

class DecideResponse(_message.Message):
    __slots__ = ("decision", "reason", "decision_path", "approval_request_id")
    DECISION_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    DECISION_PATH_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    decision: _common_pb2.Decision
    reason: str
    decision_path: str
    approval_request_id: str
    def __init__(self, decision: _Optional[_Union[_common_pb2.Decision, str]] = ..., reason: _Optional[str] = ..., decision_path: _Optional[str] = ..., approval_request_id: _Optional[str] = ...) -> None: ...

class ScopeNode(_message.Message):
    __slots__ = ("id", "org_id", "scope_path", "kind", "label", "resource_type", "resource_id", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    org_id: str
    scope_path: str
    kind: str
    label: str
    resource_type: str
    resource_id: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., org_id: _Optional[str] = ..., scope_path: _Optional[str] = ..., kind: _Optional[str] = ..., label: _Optional[str] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RegisterScopeNodeRequest(_message.Message):
    __slots__ = ("org_id", "scope_path", "kind", "label", "resource_type", "resource_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    scope_path: str
    kind: str
    label: str
    resource_type: str
    resource_id: str
    def __init__(self, org_id: _Optional[str] = ..., scope_path: _Optional[str] = ..., kind: _Optional[str] = ..., label: _Optional[str] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ...) -> None: ...

class RegisterScopeNodeResponse(_message.Message):
    __slots__ = ("node",)
    NODE_FIELD_NUMBER: _ClassVar[int]
    node: ScopeNode
    def __init__(self, node: _Optional[_Union[ScopeNode, _Mapping]] = ...) -> None: ...

class ScopeGrant(_message.Message):
    __slots__ = ("id", "org_id", "subject_id", "subject_kind", "scope_path", "role_id", "granted_by", "expires_at", "created_at", "derived_from_grant_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    GRANTED_BY_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DERIVED_FROM_GRANT_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    org_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    scope_path: str
    role_id: str
    granted_by: str
    expires_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    derived_from_grant_id: str
    def __init__(self, id: _Optional[str] = ..., org_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., scope_path: _Optional[str] = ..., role_id: _Optional[str] = ..., granted_by: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., derived_from_grant_id: _Optional[str] = ...) -> None: ...

class CollectionReadGrant(_message.Message):
    __slots__ = ("grant", "subject_label", "role_name", "actor_label")
    GRANT_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_LABEL_FIELD_NUMBER: _ClassVar[int]
    ROLE_NAME_FIELD_NUMBER: _ClassVar[int]
    ACTOR_LABEL_FIELD_NUMBER: _ClassVar[int]
    grant: ScopeGrant
    subject_label: str
    role_name: str
    actor_label: str
    def __init__(self, grant: _Optional[_Union[ScopeGrant, _Mapping]] = ..., subject_label: _Optional[str] = ..., role_name: _Optional[str] = ..., actor_label: _Optional[str] = ...) -> None: ...

class CollectionAccess(_message.Message):
    __slots__ = ("node", "read_grants")
    NODE_FIELD_NUMBER: _ClassVar[int]
    READ_GRANTS_FIELD_NUMBER: _ClassVar[int]
    node: ScopeNode
    read_grants: _containers.RepeatedCompositeFieldContainer[CollectionReadGrant]
    def __init__(self, node: _Optional[_Union[ScopeNode, _Mapping]] = ..., read_grants: _Optional[_Iterable[_Union[CollectionReadGrant, _Mapping]]] = ...) -> None: ...

class ListCollectionAccessRequest(_message.Message):
    __slots__ = ("org_id", "page_size", "page_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    page_size: int
    page_token: str
    def __init__(self, org_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListCollectionAccessResponse(_message.Message):
    __slots__ = ("collections", "next_page_token")
    COLLECTIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    collections: _containers.RepeatedCompositeFieldContainer[CollectionAccess]
    next_page_token: str
    def __init__(self, collections: _Optional[_Iterable[_Union[CollectionAccess, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GrantScopeRequest(_message.Message):
    __slots__ = ("org_id", "subject_id", "subject_kind", "scope_path", "role_id", "expires_at")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    scope_path: str
    role_id: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, org_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., scope_path: _Optional[str] = ..., role_id: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GrantScopeResponse(_message.Message):
    __slots__ = ("grant",)
    GRANT_FIELD_NUMBER: _ClassVar[int]
    grant: ScopeGrant
    def __init__(self, grant: _Optional[_Union[ScopeGrant, _Mapping]] = ...) -> None: ...

class RevokeScopeRequest(_message.Message):
    __slots__ = ("org_id", "subject_id", "subject_kind", "scope_path", "role_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    scope_path: str
    role_id: str
    def __init__(self, org_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., scope_path: _Optional[str] = ..., role_id: _Optional[str] = ...) -> None: ...

class RecordShare(_message.Message):
    __slots__ = ("id", "org_id", "resource_type", "resource_id", "subject_id", "subject_kind", "role_id", "granted_by", "expires_at", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    GRANTED_BY_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    org_id: str
    resource_type: str
    resource_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    role_id: str
    granted_by: str
    expires_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., org_id: _Optional[str] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., role_id: _Optional[str] = ..., granted_by: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ShareRecordRequest(_message.Message):
    __slots__ = ("org_id", "resource_type", "resource_id", "subject_id", "subject_kind", "role_id", "expires_at")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    resource_type: str
    resource_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    role_id: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, org_id: _Optional[str] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., role_id: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ShareRecordResponse(_message.Message):
    __slots__ = ("share",)
    SHARE_FIELD_NUMBER: _ClassVar[int]
    share: RecordShare
    def __init__(self, share: _Optional[_Union[RecordShare, _Mapping]] = ...) -> None: ...

class RevokeShareRequest(_message.Message):
    __slots__ = ("org_id", "resource_type", "resource_id", "subject_id", "subject_kind", "role_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    resource_type: str
    resource_id: str
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    role_id: str
    def __init__(self, org_id: _Optional[str] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ..., subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., role_id: _Optional[str] = ...) -> None: ...

class ListSharesRequest(_message.Message):
    __slots__ = ("org_id", "resource_type", "resource_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    resource_type: str
    resource_id: str
    def __init__(self, org_id: _Optional[str] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ...) -> None: ...

class ListSharesResponse(_message.Message):
    __slots__ = ("shares",)
    SHARES_FIELD_NUMBER: _ClassVar[int]
    shares: _containers.RepeatedCompositeFieldContainer[RecordShare]
    def __init__(self, shares: _Optional[_Iterable[_Union[RecordShare, _Mapping]]] = ...) -> None: ...

class CheckAccessRequest(_message.Message):
    __slots__ = ("subject_id", "subject_kind", "resource_type", "resource_id", "action", "org_id")
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    resource_type: str
    resource_id: str
    action: str
    org_id: str
    def __init__(self, subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., resource_type: _Optional[str] = ..., resource_id: _Optional[str] = ..., action: _Optional[str] = ..., org_id: _Optional[str] = ...) -> None: ...

class CheckAccessResponse(_message.Message):
    __slots__ = ("allowed", "reason")
    ALLOWED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    allowed: bool
    reason: str
    def __init__(self, allowed: bool = ..., reason: _Optional[str] = ...) -> None: ...

class ListAccessibleScopesRequest(_message.Message):
    __slots__ = ("subject_id", "subject_kind", "resource_type", "action", "org_id", "page_size", "page_token")
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_KIND_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    subject_id: str
    subject_kind: _common_pb2.SubjectKind
    resource_type: str
    action: str
    org_id: str
    page_size: int
    page_token: str
    def __init__(self, subject_id: _Optional[str] = ..., subject_kind: _Optional[_Union[_common_pb2.SubjectKind, str]] = ..., resource_type: _Optional[str] = ..., action: _Optional[str] = ..., org_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class GetPrincipalRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetAgentPrincipalRequest(_message.Message):
    __slots__ = ("org_id", "agent_identifier")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    agent_identifier: str
    def __init__(self, org_id: _Optional[str] = ..., agent_identifier: _Optional[str] = ...) -> None: ...

class CreateAgentPrincipalRequest(_message.Message):
    __slots__ = ("org_id", "agent_identifier", "display_name", "allowed_audiences", "allowed_scopes")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_AUDIENCES_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_SCOPES_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    agent_identifier: str
    display_name: str
    allowed_audiences: _containers.RepeatedScalarFieldContainer[str]
    allowed_scopes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, org_id: _Optional[str] = ..., agent_identifier: _Optional[str] = ..., display_name: _Optional[str] = ..., allowed_audiences: _Optional[_Iterable[str]] = ..., allowed_scopes: _Optional[_Iterable[str]] = ...) -> None: ...

class RevokePrincipalRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class DisableAgentPrincipalRequest(_message.Message):
    __slots__ = ("id", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class EnableAgentPrincipalRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ListPrincipalsRequest(_message.Message):
    __slots__ = ("org_id", "kind", "page_size", "page_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    kind: _common_pb2.PrincipalKind
    page_size: int
    page_token: str
    def __init__(self, org_id: _Optional[str] = ..., kind: _Optional[_Union[_common_pb2.PrincipalKind, str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListPrincipalsResponse(_message.Message):
    __slots__ = ("principals", "next_page_token")
    PRINCIPALS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    principals: _containers.RepeatedCompositeFieldContainer[_common_pb2.Principal]
    next_page_token: str
    def __init__(self, principals: _Optional[_Iterable[_Union[_common_pb2.Principal, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
