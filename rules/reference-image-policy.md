# External Reference Research Policy

External web/image research is **explicit**, not an automatic side effect of Visualize.

Enable only when `ReferenceResearch=true` or the user supplied external references that must be interpreted.

## Reference-first, not asset reuse

External images are references, not automatically project assets.

Capture when available:

- source/title/game/product;
- relevant high-level visual property;
- source link/citation through the host UI;
- reuse/license status when actually verified.

Search results default to `Reference Only / 仅参考`.

## Research flow

```text
Explicit ReferenceResearch
↓
Search references
↓
Extract high-level visual principles
↓
Record reference evidence
↓
Create an original visual brief
↓
Generate original concept art with `$imagegen`
```

Do not copy a searched screenshot as the proposed game art.

## Reference-game boundary

Describe the specific design language being borrowed (for example vertical lane readability or high unit silhouette contrast), not a request for a near-duplicate protected screenshot/UI/character.

## Market research separation

Image search alone is not market research. If the user asks whether a theme is commercially viable, use actual research evidence and report it separately from visual generation.

## No-search fallback

If Codex search access is unavailable:

- do not invent discovered references;
- preserve user-provided references;
- provide suggested search queries if useful;
- continue with source-grounded `$imagegen` generation when possible.
