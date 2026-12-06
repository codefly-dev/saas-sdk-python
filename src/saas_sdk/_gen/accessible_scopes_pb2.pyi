from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AccessBasis(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACCESS_BASIS_UNSPECIFIED: _ClassVar[AccessBasis]
    ACCESS_BASIS_GRANT: _ClassVar[AccessBasis]
    ACCESS_BASIS_PLATFORM_ADMINISTRATOR: _ClassVar[AccessBasis]
ACCESS_BASIS_UNSPECIFIED: AccessBasis
ACCESS_BASIS_GRANT: AccessBasis
ACCESS_BASIS_PLATFORM_ADMINISTRATOR: AccessBasis

class AccessibleScope(_message.Message):
    __slots__ = ("node_id", "scope_path", "kind", "label", "basis")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_PATH_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    BASIS_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    scope_path: str
    kind: str
    label: str
    basis: AccessBasis
    def __init__(self, node_id: _Optional[str] = ..., scope_path: _Optional[str] = ..., kind: _Optional[str] = ..., label: _Optional[str] = ..., basis: _Optional[_Union[AccessBasis, str]] = ...) -> None: ...

class ListAccessibleScopesResponse(_message.Message):
    __slots__ = ("scopes", "next_page_token")
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    scopes: _containers.RepeatedCompositeFieldContainer[AccessibleScope]
    next_page_token: str
    def __init__(self, scopes: _Optional[_Iterable[_Union[AccessibleScope, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class ListMyAccessibleScopesRequest(_message.Message):
    __slots__ = ("org_id", "resource_type", "action", "page_size", "page_token")
    ORG_ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_TYPE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    org_id: str
    resource_type: str
    action: str
    page_size: int
    page_token: str
    def __init__(self, org_id: _Optional[str] = ..., resource_type: _Optional[str] = ..., action: _Optional[str] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...
