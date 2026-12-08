# Conditional Google Drive synchronization

Use this workflow only when synchronization is requested by the user or required by applicable project instructions. Read account selection, local root, remote root, and inclusion rules from those instructions. This skill intentionally contains no personal account or fixed folder ID.

1. Discover the host's connected Google Drive tools. If an installed Drive skill is available, read its instructions before using those tools. Prefer the connected plugin when required by the project. Do not silently replace an unavailable connector with credentials or a new service.
2. Verify the configured account and remote root metadata. A folder name alone is not proof of identity. If a required account or destination is unresolved, finish local validation and request the missing information before dependent remote writes.
3. Compute each eligible file's path relative to the configured local root. Exclude paths outside that root. Apply project inclusion and exclusion rules; support files for a skill are not learning notes merely because they use `.md`.
4. Resolve each intermediate folder under its verified parent. Reuse an existing unique folder. Create missing folders only within the authorized synchronization scope. Handle all result pages; do not mistake an incomplete listing for absence. Investigate duplicate matches instead of choosing arbitrarily.
5. Query the target parent for an exact filename. Update a unique existing Markdown file while preserving its ID, or upload a new file when absent. If duplicates exist, stop writes for that target and resolve the ambiguity. Do not blindly retry a write whose outcome is unknown; inspect remote state first.
6. Upload original UTF-8 bytes with the `.md` extension and an appropriate Markdown MIME type. Do not convert to Google Docs. Use only the connector's supported upload mechanism; do not assume a local path is accessible to a remote tool.
7. Read metadata or list the verified parent after the write. Compare the name, parent, and remote byte size with the local file's byte size. Compare checksums when both sides expose a compatible checksum. If the provider omits fields, state the verification limit rather than claiming a match.
8. Report success or failure per file, a verified remote link when available, and any missing checksum verification. Preserve independent successful local work if synchronization is blocked.

Do not upload project logs, configuration, unrelated files, or non-Markdown assets unless those are explicitly included in the requested scope.
