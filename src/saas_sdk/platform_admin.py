"""Platform administrator operations routed through the caller's gateway."""

from saas_sdk._gen import platform_admin_pb2 as pb
from saas_sdk.datasource import Gateway

GetModuleEnvelopeResponse = pb.GetModuleEnvelopeResponse
PutModuleEnvelopeResponse = pb.PutModuleEnvelopeResponse

__all__ = ["GetModuleEnvelopeResponse", "PutModuleEnvelopeResponse", "get_module_envelope", "put_module_envelope"]

_SERVICE = pb.DESCRIPTOR.services_by_name["PlatformAdminService"]


def get_module_envelope(gateway: Gateway) -> GetModuleEnvelopeResponse:
    """Read the current ceiling and the authority requested by applied manifests."""
    method = _SERVICE.methods_by_name["GetModuleEnvelope"]
    return gateway.unary(
        f"/{method.containing_service.full_name}/{method.name}",
        pb.GetModuleEnvelopeRequest(),
        pb.GetModuleEnvelopeResponse,
    )


def put_module_envelope(
    gateway: Gateway, *, expected_revision: int, document: str
) -> PutModuleEnvelopeResponse:
    """Replace the ceiling if its revision still matches the operator's read."""
    method = _SERVICE.methods_by_name["PutModuleEnvelope"]
    return gateway.unary(
        f"/{method.containing_service.full_name}/{method.name}",
        pb.PutModuleEnvelopeRequest(expected_revision=expected_revision, document=document),
        pb.PutModuleEnvelopeResponse,
    )
