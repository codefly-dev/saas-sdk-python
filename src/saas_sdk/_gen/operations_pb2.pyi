from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EventTypeSnapshot(_message.Message):
    __slots__ = ("type", "visibility", "publisher", "major", "total_events", "unpublished", "last_event_at", "subscribers")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    PUBLISHER_FIELD_NUMBER: _ClassVar[int]
    MAJOR_FIELD_NUMBER: _ClassVar[int]
    TOTAL_EVENTS_FIELD_NUMBER: _ClassVar[int]
    UNPUBLISHED_FIELD_NUMBER: _ClassVar[int]
    LAST_EVENT_AT_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBERS_FIELD_NUMBER: _ClassVar[int]
    type: str
    visibility: str
    publisher: str
    major: int
    total_events: int
    unpublished: int
    last_event_at: _timestamp_pb2.Timestamp
    subscribers: int
    def __init__(self, type: _Optional[str] = ..., visibility: _Optional[str] = ..., publisher: _Optional[str] = ..., major: _Optional[int] = ..., total_events: _Optional[int] = ..., unpublished: _Optional[int] = ..., last_event_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., subscribers: _Optional[int] = ...) -> None: ...

class EventRelayHealth(_message.Message):
    __slots__ = ("total_events", "published_events", "backlog", "oldest_unpublished_at")
    TOTAL_EVENTS_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_EVENTS_FIELD_NUMBER: _ClassVar[int]
    BACKLOG_FIELD_NUMBER: _ClassVar[int]
    OLDEST_UNPUBLISHED_AT_FIELD_NUMBER: _ClassVar[int]
    total_events: int
    published_events: int
    backlog: int
    oldest_unpublished_at: _timestamp_pb2.Timestamp
    def __init__(self, total_events: _Optional[int] = ..., published_events: _Optional[int] = ..., backlog: _Optional[int] = ..., oldest_unpublished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class QueueDeadLetters(_message.Message):
    __slots__ = ("queue", "dead_letter")
    QUEUE_FIELD_NUMBER: _ClassVar[int]
    DEAD_LETTER_FIELD_NUMBER: _ClassVar[int]
    queue: str
    dead_letter: int
    def __init__(self, queue: _Optional[str] = ..., dead_letter: _Optional[int] = ...) -> None: ...

class GetEventOperationsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEventOperationsResponse(_message.Message):
    __slots__ = ("event_types", "relay", "dead_letters", "observed_at")
    EVENT_TYPES_FIELD_NUMBER: _ClassVar[int]
    RELAY_FIELD_NUMBER: _ClassVar[int]
    DEAD_LETTERS_FIELD_NUMBER: _ClassVar[int]
    OBSERVED_AT_FIELD_NUMBER: _ClassVar[int]
    event_types: _containers.RepeatedCompositeFieldContainer[EventTypeSnapshot]
    relay: EventRelayHealth
    dead_letters: _containers.RepeatedCompositeFieldContainer[QueueDeadLetters]
    observed_at: _timestamp_pb2.Timestamp
    def __init__(self, event_types: _Optional[_Iterable[_Union[EventTypeSnapshot, _Mapping]]] = ..., relay: _Optional[_Union[EventRelayHealth, _Mapping]] = ..., dead_letters: _Optional[_Iterable[_Union[QueueDeadLetters, _Mapping]]] = ..., observed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class EventSubscriptionSummary(_message.Message):
    __slots__ = ("id", "subscriber_principal_id", "type_pattern", "queue", "delivery", "created_at", "queue_dead_letter")
    ID_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBER_PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_PATTERN_FIELD_NUMBER: _ClassVar[int]
    QUEUE_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    QUEUE_DEAD_LETTER_FIELD_NUMBER: _ClassVar[int]
    id: str
    subscriber_principal_id: str
    type_pattern: str
    queue: str
    delivery: str
    created_at: _timestamp_pb2.Timestamp
    queue_dead_letter: int
    def __init__(self, id: _Optional[str] = ..., subscriber_principal_id: _Optional[str] = ..., type_pattern: _Optional[str] = ..., queue: _Optional[str] = ..., delivery: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., queue_dead_letter: _Optional[int] = ...) -> None: ...

class ListEventSubscriptionsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListEventSubscriptionsResponse(_message.Message):
    __slots__ = ("subscriptions",)
    SUBSCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    subscriptions: _containers.RepeatedCompositeFieldContainer[EventSubscriptionSummary]
    def __init__(self, subscriptions: _Optional[_Iterable[_Union[EventSubscriptionSummary, _Mapping]]] = ...) -> None: ...
