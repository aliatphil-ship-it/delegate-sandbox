# Project rules

## No external models unless explicitly requested

Use only Claude and Codex in this repository. Do not use any other model or
provider — including Gemini, OpenRouter, and anything reached through the
`delegate` plugin — unless the user explicitly asks for it in that message.

- Do not run `delegate.py on`, `run`, or `doctor`, and do not call
  `generativelanguage.googleapis.com` or `openrouter.ai`.
- Do not send repository code or files to any provider other than Claude/Codex.
- `.delegate.json` is kept with `"enabled": false`. Flip it back to `true` only
  when the user explicitly asks to resume delegation.
- A past request for delegation does not carry over; ask or wait for a new,
  explicit request each time.
