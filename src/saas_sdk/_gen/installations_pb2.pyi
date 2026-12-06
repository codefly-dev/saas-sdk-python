from google.protobuf import empty_pb2 as _empty_pb2
from saas_sdk._gen import installation_pb2 as _installation_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from saas_sdk._gen import authorization_pb2 as _authorization_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InstallationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INSTALLATION_STATUS_UNSPECIFIED: _ClassVar[InstallationStatus]
    INSTALLATION_STATUS_ACTIVE: _ClassVar[InstallationStatus]
    INSTALLATION_STATUS_REVOKED: _ClassVar[InstallationStatus]
    INSTALLATION_STATUS_PENDING: _ClassVar[InstallationStatus]
    INSTALLATION_STATUS_FAILED: _ClassVar[InstallationStatus]

class InstallationHealth(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INSTALLATION_HEALTH_UNSPECIFIED: _ClassVar[InstallationHealth]
    INSTALLATION_HEALTH_HEALTHY: _ClassVar[InstallationHealth]
    INSTALLATION_HEALTH_NO_ELIGIBLE_OWNER: _ClassVar[InstallationHealth]
    INSTALLATION_HEALTH_AGENT_REVOKED: _ClassVar[InstallationHealth]
    INSTALLATION_HEALTH_AGENT_DISABLED: _ClassVar[InstallationHealth]
    INSTALLATION_HEALTH_STANDING_GRANT_MISSING: _ClassVar[InstallationHealth]

class ReadinessConditionKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    READINESS_CONDITION_KIND_UNSPECIFIED: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_INSTALL_STEP_PENDING: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_INSTALL_STEP_FAILED: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_RECORD_UNHEALTHY: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_MODULE_PRINCIPAL_OMITTED: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_OPERATION_BINDING_OMITTED: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_SOURCE_NOT_DELEGATED: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_REACHED_MODULE_NOT_INSTALLED: _ClassVar[ReadinessConditionKind]
    READINESS_CONDITION_KIND_CARRIED_MODULE_ACCESS_NOT_DERIVED: _ClassVar[ReadinessConditionKind]

class ReadinessClearedBy(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    READINESS_CLEARED_BY_UNSPECIFIED: _ClassVar[ReadinessClearedBy]
    READINESS_CLEARED_BY_VIEWER: _ClassVar[ReadinessClearedBy]
    READINESS_CLEARED_BY_ORGANIZATION_ADMIN: _ClassVar[ReadinessClearedBy]
    READINESS_CLEARED_BY_PLATFORM_OPERATOR: _ClassVar[ReadinessClearedBy]
    READINESS_CLEARED_BY_NOBODY: _ClassVar[ReadinessClearedBy]

class ReadinessAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    READINESS_ACTION_UNSPECIFIED: _ClassVar[ReadinessAction]
    READINESS_ACTION_NONE_AT_THIS_SURFACE: _ClassVar[ReadinessAction]
    READINESS_ACTION_RETRY_INSTALL_STEP: _ClassVar[ReadinessAction]
    READINESS_ACTION_RECONNECT_SOURCE: _ClassVar[ReadinessAction]
    READINESS_ACTION_TRANSFER_OWNERSHIP: _ClassVar[ReadinessAction]
    READINESS_ACTION_INSTALL_REACHED_MODULE: _ClassVar[ReadinessAction]
    READINESS_ACTION_WAIT: _ClassVar[ReadinessAction]
INSTALLATION_STATUS_UNSPECIFIED: InstallationStatus
INSTALLATION_STATUS_ACTIVE: InstallationStatus
INSTALLATION_STATUS_REVOKED: InstallationStatus
INSTALLATION_STATUS_PENDING: InstallationStatus
INSTALLATION_STATUS_FAILED: InstallationStatus
INSTALLATION_HEALTH_UNSPECIFIED: InstallationHealth
INSTALLATION_HEALTH_HEALTHY: InstallationHealth
INSTALLATION_HEALTH_NO_ELIGIBLE_OWNER: InstallationHealth
INSTALLATION_HEALTH_AGENT_REVOKED: InstallationHealth
INSTALLATION_HEALTH_AGENT_DISABLED: InstallationHealth
INSTALLATION_HEALTH_STANDING_GRANT_MISSING: InstallationHealth
READINESS_CONDITION_KIND_UNSPECIFIED: ReadinessConditionKind
READINESS_CONDITION_KIND_INSTALL_STEP_PENDING: ReadinessConditionKind
READINESS_CONDITION_KIND_INSTALL_STEP_FAILED: ReadinessConditionKind
READINESS_CONDITION_KIND_RECORD_UNHEALTHY: ReadinessConditionKind
READINESS_CONDITION_KIND_MODULE_PRINCIPAL_OMITTED: ReadinessConditionKind
READINESS_CONDITION_KIND_OPERATION_BINDING_OMITTED: ReadinessConditionKind
READINESS_CONDITION_KIND_SOURCE_NOT_DELEGATED: ReadinessConditionKind
READINESS_CONDITION_KIND_REACHED_MODULE_NOT_INSTALLED: ReadinessConditionKind
READINESS_CONDITION_KIND_CARRIED_MODULE_ACCESS_NOT_DERIVED: ReadinessConditionKind
READINESS_CLEARED_BY_UNSPECIFIED: ReadinessClearedBy
READINESS_CLEARED_BY_VIEWER: ReadinessClearedBy
READINESS_CLEARED_BY_ORGANIZATION_ADMIN: ReadinessClearedBy
READINESS_CLEARED_BY_PLATFORM_OPERATOR: ReadinessClearedBy
READINESS_CLEARED_BY_NOBODY: ReadinessClearedBy
READINESS_ACTION_UNSPECIFIED: ReadinessAction
READINESS_ACTION_NONE_AT_THIS_SURFACE: ReadinessAction
READINESS_ACTION_RETRY_INSTALL_STEP: ReadinessAction
READINESS_ACTION_RECONNECT_SOURCE: ReadinessAction
READINESS_ACTION_TRANSFER_OWNERSHIP: ReadinessAction
READINESS_ACTION_INSTALL_REACHED_MODULE: ReadinessAction
READINESS_ACTION_WAIT: ReadinessAction

class Installation(_message.Message):
    __slots__ = ("id", "org_id", "agent_principal_id", "owner_principal_id", "co_owner_principal_ids", "root_scope_node_id", "status", "created_at", "revoked_at", "target_id", "revoked_reason", "failure_reason", "revision", "setup_state", "setup_message", "approved_generation", "upgrade_available", "access_problems")
    ID_FIELD_NUMBER: _ClassVar[int]
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    CO_OWNER_PRINCIPAL_IDS_FIELD_NUMBER: _ClassVar[int]
    ROOT_SCOPE_NODE_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    REVOKED_AT_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    REVOKED_REASON_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    SETUP_STATE_FIELD_NUMBER: _ClassVar[int]
    SETUP_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    APPROVED_GENERATION_FIELD_NUMBER: _ClassVar[int]
    UPGRADE_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    id: str
    org_id: str
    agent_principal_id: str
    owner_principal_id: str
    co_owner_principal_ids: _containers.RepeatedScalarFieldContainer[str]
    root_scope_node_id: str
    status: InstallationStatus
    created_at: _timestamp_pb2.Timestamp
    revoked_at: _timestamp_pb2.Timestamp
    target_id: str
    revoked_reason: str
    failure_reason: str
    revision: int
    setup_state: str
    setup_message: str
    approved_generation: int
    upgrade_available: bool
    access_problems: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., org_id: _Optional[str] = ..., agent_principal_id: _Optional[str] = ..., owner_principal_id: _Optional[str] = ..., co_owner_principal_ids: _Optional[_Iterable[str]] = ..., root_scope_node_id: _Optional[str] = ..., status: _Optional[_Union[InstallationStatus, str]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., revoked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., target_id: _Optional[str] = ..., revoked_reason: _Optional[str] = ..., failure_reason: _Optional[str] = ..., revision: _Optional[int] = ..., setup_state: _Optional[str] = ..., setup_message: _Optional[str] = ..., approved_generation: _Optional[int] = ..., upgrade_available: bool = ..., access_problems: _Optional[_Iterable[str]] = ...) -> None: ...

class InstallSolutionRequest(_message.Message):
    __slots__ = ("org_id", "agent_identifier", "display_name", "root_scope_label", "role_id", "owner_principal_id", "co_owner_principal_ids", "allowed_audiences", "allowed_scopes", "target_id", "scope", "approval")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    ROOT_SCOPE_LABEL_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    CO_OWNER_PRINCIPAL_IDS_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_AUDIENCES_FIELD_NUMBER: _ClassVar[int]
    ALLOWED_SCOPES_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    agent_identifier: str
    display_name: str
    root_scope_label: str
    role_id: str
    owner_principal_id: str
    co_owner_principal_ids: _containers.RepeatedScalarFieldContainer[str]
    allowed_audiences: _containers.RepeatedScalarFieldContainer[str]
    allowed_scopes: _containers.RepeatedScalarFieldContainer[str]
    target_id: str
    scope: str
    approval: _installation_pb2.ConsentApproval
    def __init__(self, org_id: _Optional[str] = ..., agent_identifier: _Optional[str] = ..., display_name: _Optional[str] = ..., root_scope_label: _Optional[str] = ..., role_id: _Optional[str] = ..., owner_principal_id: _Optional[str] = ..., co_owner_principal_ids: _Optional[_Iterable[str]] = ..., allowed_audiences: _Optional[_Iterable[str]] = ..., allowed_scopes: _Optional[_Iterable[str]] = ..., target_id: _Optional[str] = ..., scope: _Optional[str] = ..., approval: _Optional[_Union[_installation_pb2.ConsentApproval, _Mapping]] = ...) -> None: ...

class NarrowInstallationRequest(_message.Message):
    __slots__ = ("org_id", "installation_id", "scope")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    scope: str
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ..., scope: _Optional[str] = ...) -> None: ...

class RetryInstallationRequest(_message.Message):
    __slots__ = ("org_id", "installation_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ...) -> None: ...

class UninstallSolutionRequest(_message.Message):
    __slots__ = ("org_id", "installation_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ...) -> None: ...

class TransferInstallationOwnershipRequest(_message.Message):
    __slots__ = ("org_id", "installation_id", "new_owner_principal_id", "co_owner_principal_ids")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    NEW_OWNER_PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    CO_OWNER_PRINCIPAL_IDS_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    new_owner_principal_id: str
    co_owner_principal_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ..., new_owner_principal_id: _Optional[str] = ..., co_owner_principal_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class GetInstallationRequest(_message.Message):
    __slots__ = ("org_id", "installation_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ...) -> None: ...

class GetInstallationResponse(_message.Message):
    __slots__ = ("installation", "health")
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    HEALTH_FIELD_NUMBER: _ClassVar[int]
    installation: Installation
    health: InstallationHealth
    def __init__(self, installation: _Optional[_Union[Installation, _Mapping]] = ..., health: _Optional[_Union[InstallationHealth, str]] = ...) -> None: ...

class ListInstallationsRequest(_message.Message):
    __slots__ = ("org_id", "status", "page_size", "page_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    status: InstallationStatus
    page_size: int
    page_token: str
    def __init__(self, org_id: _Optional[str] = ..., status: _Optional[_Union[InstallationStatus, str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class InstallationSummary(_message.Message):
    __slots__ = ("installation", "health")
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    HEALTH_FIELD_NUMBER: _ClassVar[int]
    installation: Installation
    health: InstallationHealth
    def __init__(self, installation: _Optional[_Union[Installation, _Mapping]] = ..., health: _Optional[_Union[InstallationHealth, str]] = ...) -> None: ...

class ListInstallationsResponse(_message.Message):
    __slots__ = ("installations", "next_page_token")
    INSTALLATIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    installations: _containers.RepeatedCompositeFieldContainer[InstallationSummary]
    next_page_token: str
    def __init__(self, installations: _Optional[_Iterable[_Union[InstallationSummary, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ReviewedSolutionInstall(_message.Message):
    __slots__ = ("org_id", "actor_id", "target_id", "target", "binding_id", "release", "delivery_digest", "approval", "installation_role", "modules", "approved_roles")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    ACTOR_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    RELEASE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_DIGEST_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ROLE_FIELD_NUMBER: _ClassVar[int]
    MODULES_FIELD_NUMBER: _ClassVar[int]
    APPROVED_ROLES_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    actor_id: str
    target_id: str
    target: str
    binding_id: str
    release: str
    delivery_digest: str
    approval: _installation_pb2.ConsentApproval
    installation_role: str
    modules: _containers.RepeatedCompositeFieldContainer[ReviewedSupportingModule]
    approved_roles: _containers.RepeatedCompositeFieldContainer[_installation_pb2.OfferRole]
    def __init__(self, org_id: _Optional[str] = ..., actor_id: _Optional[str] = ..., target_id: _Optional[str] = ..., target: _Optional[str] = ..., binding_id: _Optional[str] = ..., release: _Optional[str] = ..., delivery_digest: _Optional[str] = ..., approval: _Optional[_Union[_installation_pb2.ConsentApproval, _Mapping]] = ..., installation_role: _Optional[str] = ..., modules: _Optional[_Iterable[_Union[ReviewedSupportingModule, _Mapping]]] = ..., approved_roles: _Optional[_Iterable[_Union[_installation_pb2.OfferRole, _Mapping]]] = ...) -> None: ...

class ReviewedSupportingModule(_message.Message):
    __slots__ = ("principal", "target_id", "target", "binding_id", "release", "delivery_digest", "installation_role", "reuse_installation_id", "scope", "approval", "required")
    PRINCIPAL_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    RELEASE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_DIGEST_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ROLE_FIELD_NUMBER: _ClassVar[int]
    REUSE_INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_FIELD_NUMBER: _ClassVar[int]
    principal: str
    target_id: str
    target: str
    binding_id: str
    release: str
    delivery_digest: str
    installation_role: str
    reuse_installation_id: str
    scope: str
    approval: _installation_pb2.ConsentApproval
    required: bool
    def __init__(self, principal: _Optional[str] = ..., target_id: _Optional[str] = ..., target: _Optional[str] = ..., binding_id: _Optional[str] = ..., release: _Optional[str] = ..., delivery_digest: _Optional[str] = ..., installation_role: _Optional[str] = ..., reuse_installation_id: _Optional[str] = ..., scope: _Optional[str] = ..., approval: _Optional[_Union[_installation_pb2.ConsentApproval, _Mapping]] = ..., required: bool = ...) -> None: ...

class ReviewSolutionInstallRequest(_message.Message):
    __slots__ = ("org_id", "target_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    target_id: str
    def __init__(self, org_id: _Optional[str] = ..., target_id: _Optional[str] = ...) -> None: ...

class InstallReviewedSolutionRequest(_message.Message):
    __slots__ = ("org_id", "review", "role_teams", "installer_roles")
    class RoleTeamsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    REVIEW_FIELD_NUMBER: _ClassVar[int]
    ROLE_TEAMS_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_ROLES_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    review: ReviewedSolutionInstall
    role_teams: _containers.RepeatedCompositeFieldContainer[InstallReviewedSolutionRequest.RoleTeamsEntry]
    installer_roles: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, org_id: _Optional[str] = ..., review: _Optional[_Union[ReviewedSolutionInstall, _Mapping]] = ..., role_teams: _Optional[_Iterable[_Union[InstallReviewedSolutionRequest.RoleTeamsEntry, _Mapping]]] = ..., installer_roles: _Optional[_Iterable[str]] = ...) -> None: ...

class SetUpModulePageRequest(_message.Message):
    __slots__ = ("org_id", "target_id", "role_teams", "installer_roles")
    class RoleTeamsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_TEAMS_FIELD_NUMBER: _ClassVar[int]
    INSTALLER_ROLES_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    target_id: str
    role_teams: _containers.RepeatedCompositeFieldContainer[SetUpModulePageRequest.RoleTeamsEntry]
    installer_roles: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, org_id: _Optional[str] = ..., target_id: _Optional[str] = ..., role_teams: _Optional[_Iterable[_Union[SetUpModulePageRequest.RoleTeamsEntry, _Mapping]]] = ..., installer_roles: _Optional[_Iterable[str]] = ...) -> None: ...

class ListOrganizationInstallationsRequest(_message.Message):
    __slots__ = ("org_id", "page_size", "page_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    page_size: int
    page_token: str
    def __init__(self, org_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class OrganizationInstallation(_message.Message):
    __slots__ = ("installation", "health", "target", "root_scope_path", "granted_teams", "inherited_teams", "readiness", "reached_modules")
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    HEALTH_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    ROOT_SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    GRANTED_TEAMS_FIELD_NUMBER: _ClassVar[int]
    INHERITED_TEAMS_FIELD_NUMBER: _ClassVar[int]
    READINESS_FIELD_NUMBER: _ClassVar[int]
    REACHED_MODULES_FIELD_NUMBER: _ClassVar[int]
    installation: Installation
    health: InstallationHealth
    target: AvailableSolution
    root_scope_path: str
    granted_teams: _containers.RepeatedCompositeFieldContainer[_authorization_pb2.CollectionReadGrant]
    inherited_teams: _containers.RepeatedCompositeFieldContainer[_authorization_pb2.CollectionReadGrant]
    readiness: InstallationReadiness
    reached_modules: _containers.RepeatedCompositeFieldContainer[ReachedModule]
    def __init__(self, installation: _Optional[_Union[Installation, _Mapping]] = ..., health: _Optional[_Union[InstallationHealth, str]] = ..., target: _Optional[_Union[AvailableSolution, _Mapping]] = ..., root_scope_path: _Optional[str] = ..., granted_teams: _Optional[_Iterable[_Union[_authorization_pb2.CollectionReadGrant, _Mapping]]] = ..., inherited_teams: _Optional[_Iterable[_Union[_authorization_pb2.CollectionReadGrant, _Mapping]]] = ..., readiness: _Optional[_Union[InstallationReadiness, _Mapping]] = ..., reached_modules: _Optional[_Iterable[_Union[ReachedModule, _Mapping]]] = ...) -> None: ...

class ReadinessCondition(_message.Message):
    __slots__ = ("kind", "subject", "detail", "cleared_by", "action", "source_id")
    KIND_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    CLEARED_BY_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    kind: ReadinessConditionKind
    subject: str
    detail: str
    cleared_by: ReadinessClearedBy
    action: ReadinessAction
    source_id: str
    def __init__(self, kind: _Optional[_Union[ReadinessConditionKind, str]] = ..., subject: _Optional[str] = ..., detail: _Optional[str] = ..., cleared_by: _Optional[_Union[ReadinessClearedBy, str]] = ..., action: _Optional[_Union[ReadinessAction, str]] = ..., source_id: _Optional[str] = ...) -> None: ...

class InstallationReadiness(_message.Message):
    __slots__ = ("ready", "unmet")
    READY_FIELD_NUMBER: _ClassVar[int]
    UNMET_FIELD_NUMBER: _ClassVar[int]
    ready: bool
    unmet: _containers.RepeatedCompositeFieldContainer[ReadinessCondition]
    def __init__(self, ready: bool = ..., unmet: _Optional[_Iterable[_Union[ReadinessCondition, _Mapping]]] = ...) -> None: ...

class ReachedModule(_message.Message):
    __slots__ = ("audience", "installation_id", "route_alias")
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    ROUTE_ALIAS_FIELD_NUMBER: _ClassVar[int]
    audience: str
    installation_id: str
    route_alias: str
    def __init__(self, audience: _Optional[str] = ..., installation_id: _Optional[str] = ..., route_alias: _Optional[str] = ...) -> None: ...

class ListOrganizationInstallationsResponse(_message.Message):
    __slots__ = ("installations", "next_page_token")
    INSTALLATIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    installations: _containers.RepeatedCompositeFieldContainer[OrganizationInstallation]
    next_page_token: str
    def __init__(self, installations: _Optional[_Iterable[_Union[OrganizationInstallation, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GrantInstallationToTeamRequest(_message.Message):
    __slots__ = ("org_id", "installation_id", "team_id", "role_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    team_id: str
    role_id: str
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ..., team_id: _Optional[str] = ..., role_id: _Optional[str] = ...) -> None: ...

class CarriedModuleAccess(_message.Message):
    __slots__ = ("audience", "installation_id", "scope_path", "role_id", "scopes")
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    audience: str
    installation_id: str
    scope_path: str
    role_id: str
    scopes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, audience: _Optional[str] = ..., installation_id: _Optional[str] = ..., scope_path: _Optional[str] = ..., role_id: _Optional[str] = ..., scopes: _Optional[_Iterable[str]] = ...) -> None: ...

class GrantInstallationToTeamResponse(_message.Message):
    __slots__ = ("grant", "carried", "unmet")
    GRANT_FIELD_NUMBER: _ClassVar[int]
    CARRIED_FIELD_NUMBER: _ClassVar[int]
    UNMET_FIELD_NUMBER: _ClassVar[int]
    grant: _authorization_pb2.ScopeGrant
    carried: _containers.RepeatedCompositeFieldContainer[CarriedModuleAccess]
    unmet: _containers.RepeatedCompositeFieldContainer[ReadinessCondition]
    def __init__(self, grant: _Optional[_Union[_authorization_pb2.ScopeGrant, _Mapping]] = ..., carried: _Optional[_Iterable[_Union[CarriedModuleAccess, _Mapping]]] = ..., unmet: _Optional[_Iterable[_Union[ReadinessCondition, _Mapping]]] = ...) -> None: ...

class RevokeInstallationFromTeamRequest(_message.Message):
    __slots__ = ("org_id", "installation_id", "team_id", "role_id")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_ID_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    installation_id: str
    team_id: str
    role_id: str
    def __init__(self, org_id: _Optional[str] = ..., installation_id: _Optional[str] = ..., team_id: _Optional[str] = ..., role_id: _Optional[str] = ...) -> None: ...

class AvailableSolution(_message.Message):
    __slots__ = ("target_id", "binding_id", "route_alias", "release_publisher", "release_name", "release_version", "opened_generation", "applied_generation", "installed", "kind", "roles")
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    ROUTE_ALIAS_FIELD_NUMBER: _ClassVar[int]
    RELEASE_PUBLISHER_FIELD_NUMBER: _ClassVar[int]
    RELEASE_NAME_FIELD_NUMBER: _ClassVar[int]
    RELEASE_VERSION_FIELD_NUMBER: _ClassVar[int]
    OPENED_GENERATION_FIELD_NUMBER: _ClassVar[int]
    APPLIED_GENERATION_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    ROLES_FIELD_NUMBER: _ClassVar[int]
    target_id: str
    binding_id: str
    route_alias: str
    release_publisher: str
    release_name: str
    release_version: str
    opened_generation: int
    applied_generation: int
    installed: bool
    kind: str
    roles: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, target_id: _Optional[str] = ..., binding_id: _Optional[str] = ..., route_alias: _Optional[str] = ..., release_publisher: _Optional[str] = ..., release_name: _Optional[str] = ..., release_version: _Optional[str] = ..., opened_generation: _Optional[int] = ..., applied_generation: _Optional[int] = ..., installed: bool = ..., kind: _Optional[str] = ..., roles: _Optional[_Iterable[str]] = ...) -> None: ...

class ListAvailableSolutionsRequest(_message.Message):
    __slots__ = ("org_id", "page_size", "page_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    page_size: int
    page_token: str
    def __init__(self, org_id: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListAvailableSolutionsResponse(_message.Message):
    __slots__ = ("solutions", "next_page_token")
    SOLUTIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    solutions: _containers.RepeatedCompositeFieldContainer[AvailableSolution]
    next_page_token: str
    def __init__(self, solutions: _Optional[_Iterable[_Union[AvailableSolution, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...
