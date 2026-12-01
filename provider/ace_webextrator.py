from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import WebExtratorClient, WebExtratorError


class AceWebExtratorProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            WebExtratorClient(credentials.get("acedata_bearer_token")).validate()
        except (TypeError, ValueError, WebExtratorError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
