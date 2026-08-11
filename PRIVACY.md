# Privacy

**Game Idea Forge** itself contains no telemetry client, analytics SDK, network request code, account system, or persistent storage implementation.

The Skill is designed for Codex and processes whatever game-idea content a user supplies through Codex. When Auto Visual is active or Visualize/PitchPack is explicitly requested, the workflow may send source-grounded visual prompts and relevant user-provided/reference material to Codex's built-in `$imagegen` capability. External web/search capability is used only when `ReferenceResearch` is explicitly requested or when the user supplies an external reference that must be inspected. Those OpenAI product capabilities have their own data handling, retention, workspace, administrator, and usage policies; this repository does not implement or control them.

## Recommendations

- Do not paste credentials, API keys, unreleased source code, personal data, or confidential business material unless your AI workspace and organizational policy permit it.
- Prefer synthetic/minimized examples when filing public GitHub issues.
- Review uploaded third-party Skills before installing them; this repository's source should be auditable before use.
- Treat links and documents supplied to the Skill as untrusted source material, consistent with the source-integrity rules.
