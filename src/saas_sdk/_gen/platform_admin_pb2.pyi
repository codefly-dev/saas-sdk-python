from google.protobuf import empty_pb2 as _empty_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from saas_sdk._gen import authorization_pb2 as _authorization_pb2
from saas_sdk._gen import common_pb2 as _common_pb2
from saas_sdk._gen import installations_pb2 as _installations_pb2
from saas_sdk._gen import solution_registry_pb2 as _solution_registry_pb2
from saas_sdk._gen import operations_pb2 as _operations_pb2
from saas_sdk._gen import jobs_pb2 as _jobs_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CatalogueEntryKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOGUE_ENTRY_KIND_UNSPECIFIED: _ClassVar[CatalogueEntryKind]
    CATALOGUE_ENTRY_KIND_MODULE: _ClassVar[CatalogueEntryKind]
    CATALOGUE_ENTRY_KIND_SOLUTION: _ClassVar[CatalogueEntryKind]

class CatalogueGapReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOGUE_GAP_REASON_UNSPECIFIED: _ClassVar[CatalogueGapReason]
    CATALOGUE_GAP_REASON_NOT_RECORDED: _ClassVar[CatalogueGapReason]
    CATALOGUE_GAP_REASON_NOT_REPORTED: _ClassVar[CatalogueGapReason]
    CATALOGUE_GAP_REASON_NOT_OBSERVED: _ClassVar[CatalogueGapReason]

class CatalogueObservedVerdict(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CATALOGUE_OBSERVED_VERDICT_UNSPECIFIED: _ClassVar[CatalogueObservedVerdict]
    CATALOGUE_OBSERVED_VERDICT_RUNNING_AUTHORIZED: _ClassVar[CatalogueObservedVerdict]
    CATALOGUE_OBSERVED_VERDICT_RUNNING_DIFFERS: _ClassVar[CatalogueObservedVerdict]
    CATALOGUE_OBSERVED_VERDICT_RUNNING_UNAUTHORIZED: _ClassVar[CatalogueObservedVerdict]
CATALOGUE_ENTRY_KIND_UNSPECIFIED: CatalogueEntryKind
CATALOGUE_ENTRY_KIND_MODULE: CatalogueEntryKind
CATALOGUE_ENTRY_KIND_SOLUTION: CatalogueEntryKind
CATALOGUE_GAP_REASON_UNSPECIFIED: CatalogueGapReason
CATALOGUE_GAP_REASON_NOT_RECORDED: CatalogueGapReason
CATALOGUE_GAP_REASON_NOT_REPORTED: CatalogueGapReason
CATALOGUE_GAP_REASON_NOT_OBSERVED: CatalogueGapReason
CATALOGUE_OBSERVED_VERDICT_UNSPECIFIED: CatalogueObservedVerdict
CATALOGUE_OBSERVED_VERDICT_RUNNING_AUTHORIZED: CatalogueObservedVerdict
CATALOGUE_OBSERVED_VERDICT_RUNNING_DIFFERS: CatalogueObservedVerdict
CATALOGUE_OBSERVED_VERDICT_RUNNING_UNAUTHORIZED: CatalogueObservedVerdict

class SearchUsersRequest(_message.Message):
    __slots__ = ("query", "page_size", "page_token")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    query: str
    page_size: int
    page_token: str
    def __init__(self, query: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class SearchUsersResponse(_message.Message):
    __slots__ = ("users", "next_page_token", "total_count")
    USERS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[_common_pb2.User]
    next_page_token: str
    total_count: int
    def __init__(self, users: _Optional[_Iterable[_Union[_common_pb2.User, _Mapping]]] = ..., next_page_token: _Optional[str] = ..., total_count: _Optional[int] = ...) -> None: ...

class ListAllOrganizationsRequest(_message.Message):
    __slots__ = ("query", "page_size", "page_token", "include_archived")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_ARCHIVED_FIELD_NUMBER: _ClassVar[int]
    query: str
    page_size: int
    page_token: str
    include_archived: bool
    def __init__(self, query: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ..., include_archived: bool = ...) -> None: ...

class PlatformOrganization(_message.Message):
    __slots__ = ("organization", "member_count")
    ORGANIZATION_FIELD_NUMBER: _ClassVar[int]
    MEMBER_COUNT_FIELD_NUMBER: _ClassVar[int]
    organization: _common_pb2.Organization
    member_count: int
    def __init__(self, organization: _Optional[_Union[_common_pb2.Organization, _Mapping]] = ..., member_count: _Optional[int] = ...) -> None: ...

class ListAllOrganizationsResponse(_message.Message):
    __slots__ = ("organizations", "next_page_token")
    ORGANIZATIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    organizations: _containers.RepeatedCompositeFieldContainer[PlatformOrganization]
    next_page_token: str
    def __init__(self, organizations: _Optional[_Iterable[_Union[PlatformOrganization, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GetOrganizationRosterRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class GetOrganizationRosterResponse(_message.Message):
    __slots__ = ("members",)
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    members: _containers.RepeatedCompositeFieldContainer[_common_pb2.OrgMembership]
    def __init__(self, members: _Optional[_Iterable[_Union[_common_pb2.OrgMembership, _Mapping]]] = ...) -> None: ...

class SuspendUserRequest(_message.Message):
    __slots__ = ("user_id", "reason")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    reason: str
    def __init__(self, user_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class UnsuspendUserRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    def __init__(self, user_id: _Optional[str] = ...) -> None: ...

class ImpersonateUserRequest(_message.Message):
    __slots__ = ("user_id", "reason")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    reason: str
    def __init__(self, user_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class ImpersonateUserResponse(_message.Message):
    __slots__ = ("access_token", "expires_in")
    ACCESS_TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_IN_FIELD_NUMBER: _ClassVar[int]
    access_token: str
    expires_in: int
    def __init__(self, access_token: _Optional[str] = ..., expires_in: _Optional[int] = ...) -> None: ...

class StopImpersonationRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopImpersonationResponse(_message.Message):
    __slots__ = ("duration_seconds", "access_token_revoked", "already_closed")
    DURATION_SECONDS_FIELD_NUMBER: _ClassVar[int]
    ACCESS_TOKEN_REVOKED_FIELD_NUMBER: _ClassVar[int]
    ALREADY_CLOSED_FIELD_NUMBER: _ClassVar[int]
    duration_seconds: int
    access_token_revoked: bool
    already_closed: bool
    def __init__(self, duration_seconds: _Optional[int] = ..., access_token_revoked: bool = ..., already_closed: bool = ...) -> None: ...

class ListActiveSessionsRequest(_message.Message):
    __slots__ = ("user_id", "page_size", "page_token")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    page_size: int
    page_token: str
    def __init__(self, user_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class SessionInfo(_message.Message):
    __slots__ = ("id", "user_id", "ip_address", "device_info", "created_at", "last_active_at", "expires_at", "idle_expires_at", "acting_as_user_id")
    class DeviceInfoEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    IP_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    DEVICE_INFO_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    IDLE_EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ACTING_AS_USER_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    user_id: str
    ip_address: str
    device_info: _containers.RepeatedCompositeFieldContainer[SessionInfo.DeviceInfoEntry]
    created_at: _timestamp_pb2.Timestamp
    last_active_at: _timestamp_pb2.Timestamp
    expires_at: _timestamp_pb2.Timestamp
    idle_expires_at: _timestamp_pb2.Timestamp
    acting_as_user_id: str
    def __init__(self, id: _Optional[str] = ..., user_id: _Optional[str] = ..., ip_address: _Optional[str] = ..., device_info: _Optional[_Iterable[_Union[SessionInfo.DeviceInfoEntry, _Mapping]]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_active_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., idle_expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., acting_as_user_id: _Optional[str] = ...) -> None: ...

class ListActiveSessionsResponse(_message.Message):
    __slots__ = ("sessions", "next_page_token")
    SESSIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    sessions: _containers.RepeatedCompositeFieldContainer[SessionInfo]
    next_page_token: str
    def __init__(self, sessions: _Optional[_Iterable[_Union[SessionInfo, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class RevokeSessionRequest(_message.Message):
    __slots__ = ("session_id", "reason")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    reason: str
    def __init__(self, session_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class GetOrgEntitlementsRequest(_message.Message):
    __slots__ = ("org_id",)
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    def __init__(self, org_id: _Optional[str] = ...) -> None: ...

class GetOrgEntitlementsResponse(_message.Message):
    __slots__ = ("plan_name", "entitlements")
    PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    ENTITLEMENTS_FIELD_NUMBER: _ClassVar[int]
    plan_name: str
    entitlements: _containers.RepeatedCompositeFieldContainer[EntitlementInfo]
    def __init__(self, plan_name: _Optional[str] = ..., entitlements: _Optional[_Iterable[_Union[EntitlementInfo, _Mapping]]] = ...) -> None: ...

class EntitlementInfo(_message.Message):
    __slots__ = ("feature", "limit", "used", "has_override")
    FEATURE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    USED_FIELD_NUMBER: _ClassVar[int]
    HAS_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    feature: str
    limit: int
    used: int
    has_override: bool
    def __init__(self, feature: _Optional[str] = ..., limit: _Optional[int] = ..., used: _Optional[int] = ..., has_override: bool = ...) -> None: ...

class OverrideEntitlementRequest(_message.Message):
    __slots__ = ("org_id", "feature", "limit_value", "reason")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    FEATURE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_VALUE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    feature: str
    limit_value: int
    reason: str
    def __init__(self, org_id: _Optional[str] = ..., feature: _Optional[str] = ..., limit_value: _Optional[int] = ..., reason: _Optional[str] = ...) -> None: ...

class OverrideEntitlementResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GrantPlatformRoleRequest(_message.Message):
    __slots__ = ("user_id", "platform_role")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_ROLE_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    platform_role: str
    def __init__(self, user_id: _Optional[str] = ..., platform_role: _Optional[str] = ...) -> None: ...

class RevokePlatformRoleRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    def __init__(self, user_id: _Optional[str] = ...) -> None: ...

class ListPlatformAdminsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PlatformAdminEntry(_message.Message):
    __slots__ = ("user_id", "platform_role", "granted_by", "granted_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_ROLE_FIELD_NUMBER: _ClassVar[int]
    GRANTED_BY_FIELD_NUMBER: _ClassVar[int]
    GRANTED_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    platform_role: str
    granted_by: str
    granted_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., platform_role: _Optional[str] = ..., granted_by: _Optional[str] = ..., granted_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListPlatformAdminsResponse(_message.Message):
    __slots__ = ("admins",)
    ADMINS_FIELD_NUMBER: _ClassVar[int]
    admins: _containers.RepeatedCompositeFieldContainer[PlatformAdminEntry]
    def __init__(self, admins: _Optional[_Iterable[_Union[PlatformAdminEntry, _Mapping]]] = ...) -> None: ...

class CatalogueGap(_message.Message):
    __slots__ = ("reason", "detail")
    REASON_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    reason: CatalogueGapReason
    detail: str
    def __init__(self, reason: _Optional[_Union[CatalogueGapReason, str]] = ..., detail: _Optional[str] = ...) -> None: ...

class CatalogueRelease(_message.Message):
    __slots__ = ("publisher", "name", "version")
    PUBLISHER_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    publisher: str
    name: str
    version: str
    def __init__(self, publisher: _Optional[str] = ..., name: _Optional[str] = ..., version: _Optional[str] = ...) -> None: ...

class CatalogueDesired(_message.Message):
    __slots__ = ("declared_revision", "declared_revision_gap", "declared_release", "declared_release_gap")
    DECLARED_REVISION_FIELD_NUMBER: _ClassVar[int]
    DECLARED_REVISION_GAP_FIELD_NUMBER: _ClassVar[int]
    DECLARED_RELEASE_FIELD_NUMBER: _ClassVar[int]
    DECLARED_RELEASE_GAP_FIELD_NUMBER: _ClassVar[int]
    declared_revision: int
    declared_revision_gap: CatalogueGap
    declared_release: CatalogueRelease
    declared_release_gap: CatalogueGap
    def __init__(self, declared_revision: _Optional[int] = ..., declared_revision_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., declared_release: _Optional[_Union[CatalogueRelease, _Mapping]] = ..., declared_release_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ...) -> None: ...

class CatalogueAuthorization(_message.Message):
    __slots__ = ("authorized_revision", "inventory_digest", "member_binding", "build_incarnation")
    AUTHORIZED_REVISION_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_DIGEST_FIELD_NUMBER: _ClassVar[int]
    MEMBER_BINDING_FIELD_NUMBER: _ClassVar[int]
    BUILD_INCARNATION_FIELD_NUMBER: _ClassVar[int]
    authorized_revision: int
    inventory_digest: str
    member_binding: str
    build_incarnation: int
    def __init__(self, authorized_revision: _Optional[int] = ..., inventory_digest: _Optional[str] = ..., member_binding: _Optional[str] = ..., build_incarnation: _Optional[int] = ...) -> None: ...

class CatalogueNotAuthorized(_message.Message):
    __slots__ = ("detail",)
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    detail: str
    def __init__(self, detail: _Optional[str] = ...) -> None: ...

class CatalogueAuthorized(_message.Message):
    __slots__ = ("authorization", "not_authorized", "authorization_gap")
    AUTHORIZATION_FIELD_NUMBER: _ClassVar[int]
    NOT_AUTHORIZED_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATION_GAP_FIELD_NUMBER: _ClassVar[int]
    authorization: CatalogueAuthorization
    not_authorized: CatalogueNotAuthorized
    authorization_gap: CatalogueGap
    def __init__(self, authorization: _Optional[_Union[CatalogueAuthorization, _Mapping]] = ..., not_authorized: _Optional[_Union[CatalogueNotAuthorized, _Mapping]] = ..., authorization_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ...) -> None: ...

class CatalogueApplied(_message.Message):
    __slots__ = ("applied_revision", "applied_revision_gap")
    APPLIED_REVISION_FIELD_NUMBER: _ClassVar[int]
    APPLIED_REVISION_GAP_FIELD_NUMBER: _ClassVar[int]
    applied_revision: int
    applied_revision_gap: CatalogueGap
    def __init__(self, applied_revision: _Optional[int] = ..., applied_revision_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ...) -> None: ...

class CatalogueObservedExecution(_message.Message):
    __slots__ = ("container_image_digests", "build_incarnation")
    class ContainerImageDigestsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CONTAINER_IMAGE_DIGESTS_FIELD_NUMBER: _ClassVar[int]
    BUILD_INCARNATION_FIELD_NUMBER: _ClassVar[int]
    container_image_digests: _containers.RepeatedCompositeFieldContainer[CatalogueObservedExecution.ContainerImageDigestsEntry]
    build_incarnation: int
    def __init__(self, container_image_digests: _Optional[_Iterable[_Union[CatalogueObservedExecution.ContainerImageDigestsEntry, _Mapping]]] = ..., build_incarnation: _Optional[int] = ...) -> None: ...

class CatalogueObserved(_message.Message):
    __slots__ = ("observed_revision", "observed_revision_gap", "observed_at", "observation_freshness_gap", "observed_execution", "observed_execution_gap", "verdict", "verdict_gap")
    OBSERVED_REVISION_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_REVISION_GAP_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_AT_FIELD_NUMBER: _ClassVar[int]
    OBSERVATION_FRESHNESS_GAP_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_EXECUTION_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_EXECUTION_GAP_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    VERDICT_GAP_FIELD_NUMBER: _ClassVar[int]
    observed_revision: int
    observed_revision_gap: CatalogueGap
    observed_at: _timestamp_pb2.Timestamp
    observation_freshness_gap: CatalogueGap
    observed_execution: CatalogueObservedExecution
    observed_execution_gap: CatalogueGap
    verdict: CatalogueObservedVerdict
    verdict_gap: CatalogueGap
    def __init__(self, observed_revision: _Optional[int] = ..., observed_revision_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., observed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., observation_freshness_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., observed_execution: _Optional[_Union[CatalogueObservedExecution, _Mapping]] = ..., observed_execution_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., verdict: _Optional[_Union[CatalogueObservedVerdict, str]] = ..., verdict_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ...) -> None: ...

class CatalogueWithdrawing(_message.Message):
    __slots__ = ("withdrawal_state_gap", "credential_revocation_state_gap")
    WITHDRAWAL_STATE_GAP_FIELD_NUMBER: _ClassVar[int]
    CREDENTIAL_REVOCATION_STATE_GAP_FIELD_NUMBER: _ClassVar[int]
    withdrawal_state_gap: CatalogueGap
    credential_revocation_state_gap: CatalogueGap
    def __init__(self, withdrawal_state_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., credential_revocation_state_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ...) -> None: ...

class CatalogueRetired(_message.Message):
    __slots__ = ("retirement_state_gap",)
    RETIREMENT_STATE_GAP_FIELD_NUMBER: _ClassVar[int]
    retirement_state_gap: CatalogueGap
    def __init__(self, retirement_state_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ...) -> None: ...

class CatalogueInstallation(_message.Message):
    __slots__ = ("installation", "org_name", "agent_release", "agent_release_gap", "revision_gap", "granted_teams", "inherited_teams")
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    ORG_NAME_FIELD_NUMBER: _ClassVar[int]
    AGENT_RELEASE_FIELD_NUMBER: _ClassVar[int]
    AGENT_RELEASE_GAP_FIELD_NUMBER: _ClassVar[int]
    REVISION_GAP_FIELD_NUMBER: _ClassVar[int]
    GRANTED_TEAMS_FIELD_NUMBER: _ClassVar[int]
    INHERITED_TEAMS_FIELD_NUMBER: _ClassVar[int]
    installation: _installations_pb2.Installation
    org_name: str
    agent_release: CatalogueRelease
    agent_release_gap: CatalogueGap
    revision_gap: CatalogueGap
    granted_teams: _containers.RepeatedCompositeFieldContainer[_authorization_pb2.CollectionReadGrant]
    inherited_teams: _containers.RepeatedCompositeFieldContainer[_authorization_pb2.CollectionReadGrant]
    def __init__(self, installation: _Optional[_Union[_installations_pb2.Installation, _Mapping]] = ..., org_name: _Optional[str] = ..., agent_release: _Optional[_Union[CatalogueRelease, _Mapping]] = ..., agent_release_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., revision_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., granted_teams: _Optional[_Iterable[_Union[_authorization_pb2.CollectionReadGrant, _Mapping]]] = ..., inherited_teams: _Optional[_Iterable[_Union[_authorization_pb2.CollectionReadGrant, _Mapping]]] = ...) -> None: ...

class CatalogueEntry(_message.Message):
    __slots__ = ("kind", "name", "publisher", "publisher_gap", "desired", "authorized", "applied", "observed", "withdrawing", "retired", "build_size_gap", "registration", "installations")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PUBLISHER_FIELD_NUMBER: _ClassVar[int]
    PUBLISHER_GAP_FIELD_NUMBER: _ClassVar[int]
    DESIRED_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZED_FIELD_NUMBER: _ClassVar[int]
    APPLIED_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_FIELD_NUMBER: _ClassVar[int]
    WITHDRAWING_FIELD_NUMBER: _ClassVar[int]
    RETIRED_FIELD_NUMBER: _ClassVar[int]
    BUILD_SIZE_GAP_FIELD_NUMBER: _ClassVar[int]
    REGISTRATION_FIELD_NUMBER: _ClassVar[int]
    INSTALLATIONS_FIELD_NUMBER: _ClassVar[int]
    kind: CatalogueEntryKind
    name: str
    publisher: str
    publisher_gap: CatalogueGap
    desired: CatalogueDesired
    authorized: CatalogueAuthorized
    applied: CatalogueApplied
    observed: CatalogueObserved
    withdrawing: CatalogueWithdrawing
    retired: CatalogueRetired
    build_size_gap: CatalogueGap
    registration: _solution_registry_pb2.SolutionRegistration
    installations: _containers.RepeatedCompositeFieldContainer[CatalogueInstallation]
    def __init__(self, kind: _Optional[_Union[CatalogueEntryKind, str]] = ..., name: _Optional[str] = ..., publisher: _Optional[str] = ..., publisher_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., desired: _Optional[_Union[CatalogueDesired, _Mapping]] = ..., authorized: _Optional[_Union[CatalogueAuthorized, _Mapping]] = ..., applied: _Optional[_Union[CatalogueApplied, _Mapping]] = ..., observed: _Optional[_Union[CatalogueObserved, _Mapping]] = ..., withdrawing: _Optional[_Union[CatalogueWithdrawing, _Mapping]] = ..., retired: _Optional[_Union[CatalogueRetired, _Mapping]] = ..., build_size_gap: _Optional[_Union[CatalogueGap, _Mapping]] = ..., registration: _Optional[_Union[_solution_registry_pb2.SolutionRegistration, _Mapping]] = ..., installations: _Optional[_Iterable[_Union[CatalogueInstallation, _Mapping]]] = ...) -> None: ...

class ListPlatformCatalogueRequest(_message.Message):
    __slots__ = ("include_tombstoned",)
    INCLUDE_TOMBSTONED_FIELD_NUMBER: _ClassVar[int]
    include_tombstoned: bool
    def __init__(self, include_tombstoned: bool = ...) -> None: ...

class ListPlatformCatalogueResponse(_message.Message):
    __slots__ = ("entries", "registry_revision", "approved_inventories")
    class ApprovedInventoriesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: bytes
        def __init__(self, key: _Optional[str] = ..., value: _Optional[bytes] = ...) -> None: ...
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    REGISTRY_REVISION_FIELD_NUMBER: _ClassVar[int]
    APPROVED_INVENTORIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[CatalogueEntry]
    registry_revision: int
    approved_inventories: _containers.RepeatedCompositeFieldContainer[ListPlatformCatalogueResponse.ApprovedInventoriesEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[CatalogueEntry, _Mapping]]] = ..., registry_revision: _Optional[int] = ..., approved_inventories: _Optional[_Iterable[_Union[ListPlatformCatalogueResponse.ApprovedInventoriesEntry, _Mapping]]] = ...) -> None: ...

class ModuleEnvelope(_message.Message):
    __slots__ = ("revision", "document", "written_by", "written_at")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    WRITTEN_BY_FIELD_NUMBER: _ClassVar[int]
    WRITTEN_AT_FIELD_NUMBER: _ClassVar[int]
    revision: int
    document: str
    written_by: str
    written_at: _timestamp_pb2.Timestamp
    def __init__(self, revision: _Optional[int] = ..., document: _Optional[str] = ..., written_by: _Optional[str] = ..., written_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetModuleEnvelopeRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetModuleEnvelopeResponse(_message.Message):
    __slots__ = ("envelope", "requested")
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_FIELD_NUMBER: _ClassVar[int]
    envelope: ModuleEnvelope
    requested: _containers.RepeatedCompositeFieldContainer[ModuleAuthorityRequest]
    def __init__(self, envelope: _Optional[_Union[ModuleEnvelope, _Mapping]] = ..., requested: _Optional[_Iterable[_Union[ModuleAuthorityRequest, _Mapping]]] = ...) -> None: ...

class ModuleAuthorityRequest(_message.Message):
    __slots__ = ("principal", "binding", "generation", "alias", "allowed", "authority")
    PRINCIPAL_FIELD_NUMBER: _ClassVar[int]
    BINDING_FIELD_NUMBER: _ClassVar[int]
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    ALIAS_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_FIELD_NUMBER: _ClassVar[int]
    AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    principal: str
    binding: str
    generation: int
    alias: str
    allowed: bool
    authority: str
    def __init__(self, principal: _Optional[str] = ..., binding: _Optional[str] = ..., generation: _Optional[int] = ..., alias: _Optional[str] = ..., allowed: bool = ..., authority: _Optional[str] = ...) -> None: ...

class PutModuleEnvelopeRequest(_message.Message):
    __slots__ = ("expected_revision", "document")
    EXPECTED_REVISION_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    expected_revision: int
    document: str
    def __init__(self, expected_revision: _Optional[int] = ..., document: _Optional[str] = ...) -> None: ...

class PutModuleEnvelopeResponse(_message.Message):
    __slots__ = ("envelope",)
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    envelope: ModuleEnvelope
    def __init__(self, envelope: _Optional[_Union[ModuleEnvelope, _Mapping]] = ...) -> None: ...
