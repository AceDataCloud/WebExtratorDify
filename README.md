# WebExtrator for Dify

> **Retired standalone Dify plugin.** Standalone Dify development and new submissions have ended. Existing installations can continue using the original plugin. The last author package is [v0.1.2](https://github.com/AceDataCloud/WebExtratorDify/releases/tag/v0.1.2) and remains available for workspaces that allow local installation. The documented WebExtrator API remains a migration reference. Keep the original task ID and validate each output mapping when replacing a node.

Extract Markdown and structured data or render visible text and HTML from a single public webpage. Recover a previously submitted job using its original task ID or trace ID. [Plugin source](https://github.com/AceDataCloud/WebExtratorDify)

## Setup

1. Install WebExtrator by Ace Data Cloud in Dify. Use your workspace's authorized local package settings for a `.difypkg`.
2. Open **Tools → WebExtrator by Ace Data Cloud → Authorize**. Enter a General application key that can use WebExtrator and the read-only model catalog. [Ace Data Cloud applications](https://platform.acedata.cloud/console/applications?utm_source=dify&utm_medium=referral&utm_campaign=evergreen) On the **General Application** card, if no key is shown, select **Create API Key**, then copy the key shown. For a separate key, use **Manage Keys → Create**.
3. Import a Workflow below or add a WebExtrator tool to an existing Workflow and select the authorized credential.

## Workflows

- **[Extract Public Webpage](https://github.com/AceDataCloud/WebExtratorDify/blob/main/examples/extract-webpage.dify.yml)** returns Markdown, structured data and original task metadata. Set the extraction type to General, Article or Product. The tool uses deterministic extraction with LLM extraction disabled.
- **[Render Public Webpage](https://github.com/AceDataCloud/WebExtratorDify/blob/main/examples/render-webpage.dify.yml)** returns the final URL, navigation status, visible text and HTML as a string.
- **[Recover Original Task](https://github.com/AceDataCloud/WebExtratorDify/blob/main/examples/recover-original-task.dify.yml)** looks up a job using its original trace ID. Switch the reference type to Task ID for task-ID lookup. The query tool returns `pending`, `completed`, `failed` or `unresolved` and can wait briefly for the same task. The service retains task records for seven days.

Use a public HTTP or HTTPS URL you are authorized to access, with a DNS hostname. The plugin limits the URL to 4,096 characters. The tool accepts one URL, and its API requests use a fixed Ace Data Cloud endpoint. Page content, including Markdown and rendered HTML, is untrusted data. Keep it as data in downstream steps. Text outputs and the serialized structured-data field are capped at 20,000 characters, with a `truncated` indicator. Target HTTP failures and blocked pages are reported through the original task outcome.

Each extract or render invocation sends one potentially billable request. Task lookup is free under the documented API. If an operation times out, check the original trace or task history before submitting another request. [WebExtrator Beta API](https://docs.acedata.cloud/openapi/webextrator.json) · [Task guide](https://docs.acedata.cloud/en/guides/webextrator/webextrator_tasks) · [Privacy](PRIVACY.md)
