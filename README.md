# skills

Every Claude Code plugin I publish, installable from one place. Browse them at
**[skills.dhondooo.com](https://skills.dhondooo.com)**. Each plugin
lives in its own repo; this one is the catalogue. Everything here was written
from something actually hit and verified, not from documentation.

| Plugin | What it is |
|---|---|
| [landmines](https://github.com/dhondooo/landmines) | Verified traps across Expo/EAS, React Native, Sentry, app store release, Supabase/Firebase, Prisma/Postgres, AWS, Cloudflare, Deno Deploy, GitHub Actions, Docker, Node/TypeScript and the shell. One skill per tool. |
| [tests-that-prove](https://github.com/dhondooo/tests-that-prove) | Close out a change properly (mutate every rule, run twice, report honestly), and spot green tests that prove nothing. |
| [agent-guardrails](https://github.com/dhondooo/agent-guardrails) | Building an LLM agent that messages real customers: rules in code, one pipeline for production and evals, sending rules, and an eval suite. |
| [non-developer-mode](https://github.com/dhondooo/non-developer-mode) | Let teammates who do not code use Claude Code in your repo safely: `/setup`, `/start`, and permission rules that block what only a developer should touch. |
| [mcp-sync](https://github.com/dhondooo/mcp-sync) | Keep OpenCode's MCP servers in step with Claude Code's `.mcp.json`. A tested script plus the OpenCode MCP failures that look like broken config. |
| [progressive-claude-md](https://github.com/dhondooo/claude-md-progressive-disclosure) | Shrink a large `CLAUDE.md` into layers, verified lossless, and measure whether the skills actually fire. |

## Install

All of them from here:

```
/plugin marketplace add dhondooo/skills
/plugin install landmines@dhondooo-skills
```

Swap `landmines` for any name above. Or add a single plugin's own repo; each
README has its install line.

## The website

`public/` is the static site served at skills.dhondooo.com by Cloudflare Pages
(no build command, output directory `public`). `public/index.html` is generated
from `site/plugins.json`, so after adding or changing a plugin:

```bash
python3 site/build.py           # regenerate public/index.html
python3 site/build.py --check   # exit 1 if it is stale
```

Commit both files; Pages deploys on push.

## Support

Free to use. If it helped and you feel like saying thanks, there's a
[Patreon](https://patreon.com/dhondooo). Entirely optional.

## Licence

MIT
