from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SolutionRegistrationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOLUTION_REGISTRATION_STATUS_UNSPECIFIED: _ClassVar[SolutionRegistrationStatus]
    SOLUTION_REGISTRATION_STATUS_ACTIVE: _ClassVar[SolutionRegistrationStatus]
    SOLUTION_REGISTRATION_STATUS_PENDING: _ClassVar[SolutionRegistrationStatus]
    SOLUTION_REGISTRATION_STATUS_TOMBSTONED: _ClassVar[SolutionRegistrationStatus]

class SolutionDeclaredKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SOLUTION_DECLARED_KIND_UNSPECIFIED: _ClassVar[SolutionDeclaredKind]
    SOLUTION_DECLARED_KIND_SOLUTION: _ClassVar[SolutionDeclaredKind]
    SOLUTION_DECLARED_KIND_MODULE: _ClassVar[SolutionDeclaredKind]
SOLUTION_REGISTRATION_STATUS_UNSPECIFIED: SolutionRegistrationStatus
SOLUTION_REGISTRATION_STATUS_ACTIVE: SolutionRegistrationStatus
SOLUTION_REGISTRATION_STATUS_PENDING: SolutionRegistrationStatus
SOLUTION_REGISTRATION_STATUS_TOMBSTONED: SolutionRegistrationStatus
SOLUTION_DECLARED_KIND_UNSPECIFIED: SolutionDeclaredKind
SOLUTION_DECLARED_KIND_SOLUTION: SolutionDeclaredKind
SOLUTION_DECLARED_KIND_MODULE: SolutionDeclaredKind

class SolutionFrontendBinding(_message.Message):
    __slots__ = ("revision", "manifest")
    REVISION_FIELD_NUMBER: _ClassVar[int]
    MANIFEST_FIELD_NUMBER: _ClassVar[int]
    revision: int
    manifest: str
    def __init__(self, revision: _Optional[int] = ..., manifest: _Optional[str] = ...) -> None: ...

class SolutionRegistration(_message.Message):
    __slots__ = ("solution_id", "publisher", "revision", "status", "frontend", "updated_at", "tombstoned_at", "declared", "group")
    SOLUTION_ID_FIELD_NUMBER: _ClassVar[int]
    PUBLISHER_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FRONTEND_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    TOMBSTONED_AT_FIELD_NUMBER: _ClassVar[int]
    DECLARED_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    solution_id: str
    publisher: str
    revision: int
    status: SolutionRegistrationStatus
    frontend: SolutionFrontendBinding
    updated_at: _timestamp_pb2.Timestamp
    tombstoned_at: _timestamp_pb2.Timestamp
    declared: SolutionDeclaredBinding
    group: SolutionGroup
    def __init__(self, solution_id: _Optional[str] = ..., publisher: _Optional[str] = ..., revision: _Optional[int] = ..., status: _Optional[_Union[SolutionRegistrationStatus, str]] = ..., frontend: _Optional[_Union[SolutionFrontendBinding, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., tombstoned_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., declared: _Optional[_Union[SolutionDeclaredBinding, _Mapping]] = ..., group: _Optional[_Union[SolutionGroup, _Mapping]] = ...) -> None: ...

class SolutionGroup(_message.Message):
    __slots__ = ("id", "title", "order")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    order: int
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., order: _Optional[int] = ...) -> None: ...

class ListSolutionRegistrationsRequest(_message.Message):
    __slots__ = ("include_tombstoned",)
    INCLUDE_TOMBSTONED_FIELD_NUMBER: _ClassVar[int]
    include_tombstoned: bool
    def __init__(self, include_tombstoned: bool = ...) -> None: ...

class ListSolutionRegistrationsResponse(_message.Message):
    __slots__ = ("registrations", "registry_revision")
    REGISTRATIONS_FIELD_NUMBER: _ClassVar[int]
    REGISTRY_REVISION_FIELD_NUMBER: _ClassVar[int]
    registrations: _containers.RepeatedCompositeFieldContainer[SolutionRegistration]
    registry_revision: int
    def __init__(self, registrations: _Optional[_Iterable[_Union[SolutionRegistration, _Mapping]]] = ..., registry_revision: _Optional[int] = ...) -> None: ...

class SolutionDeclaredBinding(_message.Message):
    __slots__ = ("binding_id", "generation", "release", "target_id", "kind")
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    RELEASE_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    binding_id: str
    generation: int
    release: str
    target_id: str
    kind: SolutionDeclaredKind
    def __init__(self, binding_id: _Optional[str] = ..., generation: _Optional[int] = ..., release: _Optional[str] = ..., target_id: _Optional[str] = ..., kind: _Optional[_Union[SolutionDeclaredKind, str]] = ...) -> None: ...

class SolutionHostBindingGeneration(_message.Message):
    __slots__ = ("generation", "digest", "document", "at")
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    DIGEST_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    generation: int
    digest: str
    document: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, generation: _Optional[int] = ..., digest: _Optional[str] = ..., document: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SolutionHostBindingAppliedGeneration(_message.Message):
    __slots__ = ("generation", "removed", "routes", "solution_id", "release", "endpoint_delivery")
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    REMOVED_FIELD_NUMBER: _ClassVar[int]
    ROUTES_FIELD_NUMBER: _ClassVar[int]
    SOLUTION_ID_FIELD_NUMBER: _ClassVar[int]
    RELEASE_FIELD_NUMBER: _ClassVar[int]
    ENDPOINT_DELIVERY_FIELD_NUMBER: _ClassVar[int]
    generation: SolutionHostBindingGeneration
    removed: bool
    routes: _containers.RepeatedScalarFieldContainer[str]
    solution_id: str
    release: str
    endpoint_delivery: bytes
    def __init__(self, generation: _Optional[_Union[SolutionHostBindingGeneration, _Mapping]] = ..., removed: bool = ..., routes: _Optional[_Iterable[str]] = ..., solution_id: _Optional[str] = ..., release: _Optional[str] = ..., endpoint_delivery: _Optional[bytes] = ...) -> None: ...

class SolutionHostBindingState(_message.Message):
    __slots__ = ("binding_id", "host_coordinate", "host_component", "desired", "applied", "pending_generation", "pending_reason", "pending_since", "registration", "updated_at")
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    HOST_COORDINATE_FIELD_NUMBER: _ClassVar[int]
    HOST_COMPONENT_FIELD_NUMBER: _ClassVar[int]
    DESIRED_FIELD_NUMBER: _ClassVar[int]
    APPLIED_FIELD_NUMBER: _ClassVar[int]
    PENDING_GENERATION_FIELD_NUMBER: _ClassVar[int]
    PENDING_REASON_FIELD_NUMBER: _ClassVar[int]
    PENDING_SINCE_FIELD_NUMBER: _ClassVar[int]
    REGISTRATION_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    binding_id: str
    host_coordinate: str
    host_component: str
    desired: SolutionHostBindingGeneration
    applied: SolutionHostBindingAppliedGeneration
    pending_generation: int
    pending_reason: str
    pending_since: _timestamp_pb2.Timestamp
    registration: SolutionRegistration
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, binding_id: _Optional[str] = ..., host_coordinate: _Optional[str] = ..., host_component: _Optional[str] = ..., desired: _Optional[_Union[SolutionHostBindingGeneration, _Mapping]] = ..., applied: _Optional[_Union[SolutionHostBindingAppliedGeneration, _Mapping]] = ..., pending_generation: _Optional[int] = ..., pending_reason: _Optional[str] = ..., pending_since: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., registration: _Optional[_Union[SolutionRegistration, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SolutionFrontendGeneration(_message.Message):
    __slots__ = ("generation", "target_id", "binding_id", "release", "frontend", "asset_version")
    GENERATION_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    RELEASE_FIELD_NUMBER: _ClassVar[int]
    FRONTEND_FIELD_NUMBER: _ClassVar[int]
    ASSET_VERSION_FIELD_NUMBER: _ClassVar[int]
    generation: int
    target_id: str
    binding_id: str
    release: str
    frontend: str
    asset_version: str
    def __init__(self, generation: _Optional[int] = ..., target_id: _Optional[str] = ..., binding_id: _Optional[str] = ..., release: _Optional[str] = ..., frontend: _Optional[str] = ..., asset_version: _Optional[str] = ...) -> None: ...

class ListSolutionHostBindingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListSolutionHostBindingsResponse(_message.Message):
    __slots__ = ("bindings",)
    BINDINGS_FIELD_NUMBER: _ClassVar[int]
    bindings: _containers.RepeatedCompositeFieldContainer[SolutionHostBindingState]
    def __init__(self, bindings: _Optional[_Iterable[_Union[SolutionHostBindingState, _Mapping]]] = ...) -> None: ...

class GetRetainedSolutionFrontendRequest(_message.Message):
    __slots__ = ("binding_id", "asset_version")
    BINDING_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_VERSION_FIELD_NUMBER: _ClassVar[int]
    binding_id: str
    asset_version: str
    def __init__(self, binding_id: _Optional[str] = ..., asset_version: _Optional[str] = ...) -> None: ...

class GetRetainedSolutionFrontendResponse(_message.Message):
    __slots__ = ("frontend",)
    FRONTEND_FIELD_NUMBER: _ClassVar[int]
    frontend: SolutionFrontendGeneration
    def __init__(self, frontend: _Optional[_Union[SolutionFrontendGeneration, _Mapping]] = ...) -> None: ...
