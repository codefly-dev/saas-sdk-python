from saas_sdk import platform_admin
from saas_sdk._gen import platform_admin_pb2 as pb


class Gateway:
    def __init__(self):
        self.calls = []

    def unary(self, procedure, request, response_type):
        self.calls.append((procedure, request))
        return response_type(envelope=pb.ModuleEnvelope(revision=7))


def test_envelope_methods_use_published_procedures_and_typed_messages():
    gateway = Gateway()
    read = platform_admin.get_module_envelope(gateway)
    assert isinstance(read, pb.GetModuleEnvelopeResponse)
    assert read.envelope.revision == 7
    assert list(read.requested) == []
    document = '{"revision":8}'
    written = platform_admin.put_module_envelope(
        gateway, expected_revision=read.envelope.revision, document=document
    )
    assert isinstance(written, pb.PutModuleEnvelopeResponse)
    assert gateway.calls == [
        ("/saas.accounts.v1.PlatformAdminService/GetModuleEnvelope", pb.GetModuleEnvelopeRequest()),
        (
            "/saas.accounts.v1.PlatformAdminService/PutModuleEnvelope",
            pb.PutModuleEnvelopeRequest(expected_revision=7, document=document),
        ),
    ]
