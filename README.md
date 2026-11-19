# ai-playground

## Delete all Kiro sessions and logs (macOS)

```bash
trash -v ~/.kiro/logs/* ~/.kiro/sessions/* ~/.kiro/session-index/*.jsonl
```

## Install skills hosted on private self-hosted GitLab

- https://github.com/vercel-labs/skills
- Workaround: https://github.com/vercel-labs/skills/issues/474

```bash
git clone <SSH_URL>
```

```bash
npx skills@1.8.1 add ~/Documents/Feedzai/docs --list
```

```bash
npx skills@1.8.1 add ~/Documents/Feedzai/docs --agent kiro-cli --yes
```

### Single use

```bash
npx skills@1.8.1 use ~/Documents/Feedzai/docs | pbcopy
```
