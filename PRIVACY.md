# Privacy

The plugin sends one public webpage URL and the selected operation settings to `https://api.acedata.cloud/webextrator/extract` or `https://api.acedata.cloud/webextrator/render`. It uses the workspace's stored API key. The remote WebExtrator service performs the browser rendering and extraction. The plugin passes original lookup references to the same host's `/webextrator/tasks` endpoint. Credential validation uses the read-only `/v1/models` endpoint. [Ace Data Cloud privacy policy](https://platform.acedata.cloud/privacy)

Dify may retain workflow inputs and outputs, including public page content and URLs. Enter only URLs you are authorized to send and keep confidential URLs or data out of the workflow. Rendered HTML is returned as a text value. Output and errors contain only selected fields, bounded page data, and sanitized error or trace information.
