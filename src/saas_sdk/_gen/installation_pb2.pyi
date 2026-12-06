from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CurrentInstallationRequest(_message.Message):
    __slots__ = ("parent_token", "actor_credential")
    PARENT_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ACTOR_CREDENTIAL_FIELD_NUMBER: _ClassVar[int]
    parent_token: str
    actor_credential: str
    def __init__(self, parent_token: _Optional[str] = ..., actor_credential: _Optional[str] = ...) -> None: ...

class CurrentInstallation(_message.Message):
    __slots__ = ("id", "organization_id", "target", "revision", "namespace")
    ID_FIELD_NUMBER: _ClassVar[int]
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    NAMESPACE_FIELD_NUMBER: _ClassVar[int]
    id: str
    organization_id: str
    target: str
    revision: int
    namespace: str
    def __init__(self, id: _Optional[str] = ..., organization_id: _Optional[str] = ..., target: _Optional[str] = ..., revision: _Optional[int] = ..., namespace: _Optional[str] = ...) -> None: ...

class InstallRequest(_message.Message):
    __slots__ = ("organization_id", "target", "role", "owner_person_id", "approval")
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    OWNER_PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    target: str
    role: str
    owner_person_id: str
    approval: ConsentApproval
    def __init__(self, organization_id: _Optional[str] = ..., target: _Optional[str] = ..., role: _Optional[str] = ..., owner_person_id: _Optional[str] = ..., approval: _Optional[_Union[ConsentApproval, _Mapping]] = ...) -> None: ...

class ReviewRequest(_message.Message):
    __slots__ = ("organization_id", "target")
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    target: str
    def __init__(self, organization_id: _Optional[str] = ..., target: _Optional[str] = ...) -> None: ...

class ConsentApproval(_message.Message):
    __slots__ = ("target_id", "generation", "expected_revision", "operation_id", "digest", "reach_digest")
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_REVISION_FIELD_NUMBER: _ClassVar[int]
    OPERATION_ID_FIELD_NUMBER: _ClassVar[int]
    DIGEST_FIELD_NUMBER: _ClassVar[int]
    REACH_DIGEST_FIELD_NUMBER: _ClassVar[int]
    target_id: str
    generation: int
    expected_revision: int
    operation_id: str
    digest: str
    reach_digest: str
    def __init__(self, target_id: _Optional[str] = ..., generation: _Optional[int] = ..., expected_revision: _Optional[int] = ..., operation_id: _Optional[str] = ..., digest: _Optional[str] = ..., reach_digest: _Optional[str] = ...) -> None: ...

class GrantRoleRequest(_message.Message):
    __slots__ = ("organization_id", "installation_id", "role", "person_id", "team_id")
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    installation_id: str
    role: str
    person_id: str
    team_id: str
    def __init__(self, organization_id: _Optional[str] = ..., installation_id: _Optional[str] = ..., role: _Optional[str] = ..., person_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class RevokeRoleRequest(_message.Message):
    __slots__ = ("organization_id", "installation_id", "role", "person_id", "team_id")
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    installation_id: str
    role: str
    person_id: str
    team_id: str
    def __init__(self, organization_id: _Optional[str] = ..., installation_id: _Optional[str] = ..., role: _Optional[str] = ..., person_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class ListRoleGrantsRequest(_message.Message):
    __slots__ = ("organization_id", "installation_id")
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ID_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    installation_id: str
    def __init__(self, organization_id: _Optional[str] = ..., installation_id: _Optional[str] = ...) -> None: ...

class ListRoleGrantsResponse(_message.Message):
    __slots__ = ("grants",)
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[RoleGrant]
    def __init__(self, grants: _Optional[_Iterable[_Union[RoleGrant, _Mapping]]] = ...) -> None: ...

class RoleGrant(_message.Message):
    __slots__ = ("role", "person_id", "team_id")
    ROLE_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    role: str
    person_id: str
    team_id: str
    def __init__(self, role: _Optional[str] = ..., person_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("organization_id",)
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    def __init__(self, organization_id: _Optional[str] = ...) -> None: ...

class ListResponse(_message.Message):
    __slots__ = ("installations",)
    INSTALLATIONS_FIELD_NUMBER: _ClassVar[int]
    installations: _containers.RepeatedCompositeFieldContainer[Installation]
    def __init__(self, installations: _Optional[_Iterable[_Union[Installation, _Mapping]]] = ...) -> None: ...

class Installation(_message.Message):
    __slots__ = ("id", "organization_id", "target", "status", "revision", "role", "namespace", "principal_id", "roles", "approved_generation", "upgrade_available", "unreached", "grant_removed")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATUS_UNSPECIFIED: _ClassVar[Installation.Status]
        STATUS_PENDING: _ClassVar[Installation.Status]
        STATUS_ACTIVE: _ClassVar[Installation.Status]
        STATUS_REVOKED: _ClassVar[Installation.Status]
    STATUS_UNSPECIFIED: Installation.Status
    STATUS_PENDING: Installation.Status
    STATUS_ACTIVE: Installation.Status
    STATUS_REVOKED: Installation.Status
    ID_FIELD_NUMBER: _ClassVar[int]
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    NAMESPACE_FIELD_NUMBER: _ClassVar[int]
    PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    ROLES_FIELD_NUMBER: _ClassVar[int]
    APPROVED_GENERATION_FIELD_NUMBER: _ClassVar[int]
    UPGRADE_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    UNREACHED_FIELD_NUMBER: _ClassVar[int]
    GRANT_REMOVED_FIELD_NUMBER: _ClassVar[int]
    id: str
    organization_id: str
    target: str
    status: Installation.Status
    revision: int
    role: str
    namespace: str
    principal_id: str
    roles: _containers.RepeatedScalarFieldContainer[str]
    approved_generation: int
    upgrade_available: bool
    unreached: _containers.RepeatedScalarFieldContainer[str]
    grant_removed: bool
    def __init__(self, id: _Optional[str] = ..., organization_id: _Optional[str] = ..., target: _Optional[str] = ..., status: _Optional[_Union[Installation.Status, str]] = ..., revision: _Optional[int] = ..., role: _Optional[str] = ..., namespace: _Optional[str] = ..., principal_id: _Optional[str] = ..., roles: _Optional[_Iterable[str]] = ..., approved_generation: _Optional[int] = ..., upgrade_available: bool = ..., unreached: _Optional[_Iterable[str]] = ..., grant_removed: bool = ...) -> None: ...

class InstallationNotice(_message.Message):
    __slots__ = ("installation",)
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    installation: Installation
    def __init__(self, installation: _Optional[_Union[Installation, _Mapping]] = ...) -> None: ...

class InstallationAck(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListOffersRequest(_message.Message):
    __slots__ = ("organization_id",)
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    def __init__(self, organization_id: _Optional[str] = ...) -> None: ...

class ListOffersResponse(_message.Message):
    __slots__ = ("offers",)
    OFFERS_FIELD_NUMBER: _ClassVar[int]
    offers: _containers.RepeatedCompositeFieldContainer[Offer]
    def __init__(self, offers: _Optional[_Iterable[_Union[Offer, _Mapping]]] = ...) -> None: ...

class Offer(_message.Message):
    __slots__ = ("target", "generation")
    TARGET_FIELD_NUMBER: _ClassVar[int]
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    target: str
    generation: int
    def __init__(self, target: _Optional[str] = ..., generation: _Optional[int] = ...) -> None: ...

class ReviewedOffer(_message.Message):
    __slots__ = ("approval", "target", "roles", "installation", "ceiling", "tools_composed", "installation_role", "edge_dependencies", "roles_declared", "page", "closure", "optional_edges")
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    ROLES_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    CEILING_FIELD_NUMBER: _ClassVar[int]
    TOOLS_COMPOSED_FIELD_NUMBER: _ClassVar[int]
    INSTALLATION_ROLE_FIELD_NUMBER: _ClassVar[int]
    EDGE_DEPENDENCIES_FIELD_NUMBER: _ClassVar[int]
    ROLES_DECLARED_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    CLOSURE_FIELD_NUMBER: _ClassVar[int]
    OPTIONAL_EDGES_FIELD_NUMBER: _ClassVar[int]
    approval: ConsentApproval
    target: str
    roles: _containers.RepeatedCompositeFieldContainer[OfferRole]
    installation: Installation
    ceiling: _containers.RepeatedCompositeFieldContainer[OfferBinding]
    tools_composed: bool
    installation_role: str
    edge_dependencies: _containers.RepeatedCompositeFieldContainer[OfferDependency]
    roles_declared: bool
    page: bool
    closure: _containers.RepeatedScalarFieldContainer[str]
    optional_edges: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, approval: _Optional[_Union[ConsentApproval, _Mapping]] = ..., target: _Optional[str] = ..., roles: _Optional[_Iterable[_Union[OfferRole, _Mapping]]] = ..., installation: _Optional[_Union[Installation, _Mapping]] = ..., ceiling: _Optional[_Iterable[_Union[OfferBinding, _Mapping]]] = ..., tools_composed: bool = ..., installation_role: _Optional[str] = ..., edge_dependencies: _Optional[_Iterable[_Union[OfferDependency, _Mapping]]] = ..., roles_declared: bool = ..., page: bool = ..., closure: _Optional[_Iterable[str]] = ..., optional_edges: _Optional[_Iterable[str]] = ...) -> None: ...

class OfferDependency(_message.Message):
    __slots__ = ("module", "presence")
    MODULE_FIELD_NUMBER: _ClassVar[int]
    PRESENCE_FIELD_NUMBER: _ClassVar[int]
    module: str
    presence: str
    def __init__(self, module: _Optional[str] = ..., presence: _Optional[str] = ...) -> None: ...

class OfferBinding(_message.Message):
    __slots__ = ("binding", "module", "scopes")
    BINDING_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    binding: str
    module: str
    scopes: _containers.RepeatedCompositeFieldContainer[OfferScope]
    def __init__(self, binding: _Optional[str] = ..., module: _Optional[str] = ..., scopes: _Optional[_Iterable[_Union[OfferScope, _Mapping]]] = ...) -> None: ...

class OfferRole(_message.Message):
    __slots__ = ("name", "scopes", "capabilities", "reach")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    REACH_FIELD_NUMBER: _ClassVar[int]
    name: str
    scopes: _containers.RepeatedCompositeFieldContainer[OfferScope]
    capabilities: _containers.RepeatedCompositeFieldContainer[OfferCapability]
    reach: _containers.RepeatedCompositeFieldContainer[OfferReach]
    def __init__(self, name: _Optional[str] = ..., scopes: _Optional[_Iterable[_Union[OfferScope, _Mapping]]] = ..., capabilities: _Optional[_Iterable[_Union[OfferCapability, _Mapping]]] = ..., reach: _Optional[_Iterable[_Union[OfferReach, _Mapping]]] = ...) -> None: ...

class OfferReach(_message.Message):
    __slots__ = ("path", "module", "via", "scopes", "confinement", "operations")
    PATH_FIELD_NUMBER: _ClassVar[int]
    MODULE_FIELD_NUMBER: _ClassVar[int]
    VIA_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    CONFINEMENT_FIELD_NUMBER: _ClassVar[int]
    OPERATIONS_FIELD_NUMBER: _ClassVar[int]
    path: _containers.RepeatedScalarFieldContainer[str]
    module: str
    via: str
    scopes: _containers.RepeatedCompositeFieldContainer[OfferScope]
    confinement: str
    operations: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, path: _Optional[_Iterable[str]] = ..., module: _Optional[str] = ..., via: _Optional[str] = ..., scopes: _Optional[_Iterable[_Union[OfferScope, _Mapping]]] = ..., confinement: _Optional[str] = ..., operations: _Optional[_Iterable[str]] = ...) -> None: ...

class OfferScope(_message.Message):
    __slots__ = ("resource_kind", "actions", "attached_only", "resource_ids")
    RESOURCE_KIND_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    ATTACHED_ONLY_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_IDS_FIELD_NUMBER: _ClassVar[int]
    resource_kind: str
    actions: _containers.RepeatedScalarFieldContainer[str]
    attached_only: bool
    resource_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, resource_kind: _Optional[str] = ..., actions: _Optional[_Iterable[str]] = ..., attached_only: bool = ..., resource_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class OfferCapability(_message.Message):
    __slots__ = ("module", "operation", "requires", "tools")
    MODULE_FIELD_NUMBER: _ClassVar[int]
    OPERATION_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_FIELD_NUMBER: _ClassVar[int]
    TOOLS_FIELD_NUMBER: _ClassVar[int]
    module: str
    operation: str
    requires: _containers.RepeatedCompositeFieldContainer[OfferScope]
    tools: _containers.RepeatedCompositeFieldContainer[OfferTool]
    def __init__(self, module: _Optional[str] = ..., operation: _Optional[str] = ..., requires: _Optional[_Iterable[_Union[OfferScope, _Mapping]]] = ..., tools: _Optional[_Iterable[_Union[OfferTool, _Mapping]]] = ...) -> None: ...

class OfferTool(_message.Message):
    __slots__ = ("name", "binding", "write")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BINDING_FIELD_NUMBER: _ClassVar[int]
    WRITE_FIELD_NUMBER: _ClassVar[int]
    name: str
    binding: str
    write: bool
    def __init__(self, name: _Optional[str] = ..., binding: _Optional[str] = ..., write: bool = ...) -> None: ...

class ListHeldRequest(_message.Message):
    __slots__ = ("organization_id",)
    ORGANIZATION_ID_FIELD_NUMBER: _ClassVar[int]
    organization_id: str
    def __init__(self, organization_id: _Optional[str] = ...) -> None: ...

class ListHeldResponse(_message.Message):
    __slots__ = ("installations", "composed")
    INSTALLATIONS_FIELD_NUMBER: _ClassVar[int]
    COMPOSED_FIELD_NUMBER: _ClassVar[int]
    installations: _containers.RepeatedCompositeFieldContainer[HeldInstallation]
    composed: _containers.RepeatedCompositeFieldContainer[Installation]
    def __init__(self, installations: _Optional[_Iterable[_Union[HeldInstallation, _Mapping]]] = ..., composed: _Optional[_Iterable[_Union[Installation, _Mapping]]] = ...) -> None: ...

class HeldInstallation(_message.Message):
    __slots__ = ("installation", "roles")
    INSTALLATION_FIELD_NUMBER: _ClassVar[int]
    ROLES_FIELD_NUMBER: _ClassVar[int]
    installation: Installation
    roles: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, installation: _Optional[_Union[Installation, _Mapping]] = ..., roles: _Optional[_Iterable[str]] = ...) -> None: ...
