# website

Skills for checking and improving the pages of a website, whatever it's built on: code, Webflow, Framer or anything else that serves HTML.

## Install

```bash
/plugin marketplace add thomcummings/inference-plugin
/plugin install website@inference
```

## Skills

| Skill | Use it when | What you get |
|---|---|---|
| `site-check` | You want to know how one page does for search, AI search, sharing and accessibility, and what to fix first | A level from 0 to 3 on four playbooks, the sentence a stranger takes away from the first screen, and up to five fixes with the exact new text or value and a prompt for a coding agent |

`site-check` needs `uv` and, for the rendered checks, Playwright with Chromium (`uv run --with playwright`). Without a browser it runs the HTML checks and says which ones it couldn't run.

## Licence

MIT. See [LICENSE](../../LICENSE) at the root of this repository.
