# Competitive Programming Journal

A public, AI-assisted learning journal focused on **Codeforces** and genuine competitive programming.

The repository records one Markdown file per training day using this format:

```text
journal/YYYYMMDD-competitive-programming.md
```

For example:

```text
journal/20260809-competitive-programming.md
```

The AI is a coach and recorder, not a solution vending machine. It helps with progressive hints, reasoning checks, counterexamples, debugging, editorial explanations, and post-session reflection while preserving independent problem solving.

## Daily workflow

1. Start a journal file:

   ```bash
   python3 scripts/journal.py start
   ```

2. Attempt a Codeforces problem independently.
3. Ask the AI for help according to [`AGENTS.md`](AGENTS.md).
4. Add the session to today's file:

   ```bash
   python3 scripts/journal.py add
   ```

5. Validate the repository:

   ```bash
   python3 scripts/validate_journal.py
   ```

## What each daily file records

- The day's objective
- Problems attempted and their Codeforces links
- Rating and relevant concepts
- Time spent independently
- Hint level used
- Result: solved, accepted, partial, or unsolved
- Initial approach and why it worked or failed
- Key observation and correctness reasoning
- Time and memory complexity
- Bugs and counterexamples
- Lessons and next action

## Honest progress rules

- Never mark a problem **accepted** without an accepted submission or explicit confirmation.
- Never invent a problem rating, contest result, submission status, or amount of practice.
- Distinguish independent solves from solves completed after hints or editorial reading.
- Record failed attempts because they are evidence of learning.
- Do not publish private information, credentials, tokens, or personal conversations.

## Repository structure

```text
.
├── AGENTS.md                         # Instructions for compatible AI agents
├── PROMPT.md                         # Copy-paste agent prompt
├── journal/
│   ├── TEMPLATE.md                   # Daily file template
│   └── YYYYMMDD-competitive-programming.md
├── scripts/
│   ├── journal.py                    # Create and update a daily journal
│   ├── validate_journal.py           # Validate names and required sections
│   └── publish_github.sh             # Publish/synchronize the public repository
└── .github/workflows/validate-journal.yml
```

## Publish to GitHub

After authenticating the GitHub CLI, publish or synchronize the repository with:

```bash
./scripts/publish_github.sh
```

The script targets the public repository `petreleon/competitive-programming-journal` by default.

## AI usage policy

During an independent attempt, the AI should not reveal the complete algorithm or code. Help should progress through these levels:

1. Clarify the statement or constraints.
2. Ask a guiding question.
3. Suggest a small experiment or example.
4. Point toward an invariant or observation.
5. Name the technique.
6. Give pseudocode.
7. Explain the full solution only after the learner requests it or ends the independent attempt.

During live or virtual contests, assistance should be disabled unless the session is explicitly an open-book training exercise.

## License

MIT. See [`LICENSE`](LICENSE).
