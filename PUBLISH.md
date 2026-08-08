# Publish this repository on GitHub

The intended public repository is:

```text
petreleon/competitive-programming-journal
```

## One-command publication

After extracting the archive, open a terminal inside the repository and run:

```bash
gh auth login
./scripts/publish_github.sh
```

The script will:

1. Check GitHub CLI authentication.
2. Initialize and commit the local repository when needed.
3. Create `petreleon/competitive-programming-journal` as a public repository.
4. Add the `origin` remote and push `main`.

To use a different owner or repository name:

```bash
GITHUB_OWNER=your-user GITHUB_REPO=your-repo ./scripts/publish_github.sh
```

## Equivalent manual commands

```bash
git init -b main
git add .
git commit -m "Create AI-assisted competitive programming journal"
gh auth login
gh repo create petreleon/competitive-programming-journal \
  --public \
  --description "AI-assisted Codeforces learning journal with one Markdown file per training day" \
  --source . \
  --remote origin \
  --push
```
