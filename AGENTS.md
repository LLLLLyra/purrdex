# Repository Guidelines

## Commit messages

All commits must follow the [Conventional Commits](https://www.conventionalcommits.org/) format:

```text
<type>(optional-scope): <imperative summary>
```

Use the smallest type that accurately describes the change:

- `feat`: a new user-facing capability, command, or pet package
- `fix`: a user-visible bug fix
- `docs`: documentation-only changes
- `refactor`: an internal change that neither adds a feature nor fixes a bug
- `test`: test additions or corrections
- `ci`: continuous-integration configuration
- `build`: build or packaging-system changes
- `chore`: repository maintenance that does not fit another type
- `perf`: a performance improvement
- `style`: formatting-only changes with no behavior change

Write the summary in the imperative mood, keep it concise, begin with a lowercase letter, and omit the trailing period. Prefer a scope when it makes the affected area clearer, such as `feat(cli): add release installation`.

Mark breaking changes with `!` after the type or scope and explain the migration in a `BREAKING CHANGE:` footer.

Examples:

```text
feat(pets): add silver tabby maine coon
fix(cli): roll back a partial multi-pet installation
docs: clarify manual ragdoll installation
chore: refresh spritesheet checksums
```

Keep each commit focused on one logical change. Before committing, run:

```bash
./purrdex verify
git diff --check
```

Do not push, force-push, publish releases, or rewrite already-published history unless the user explicitly requests it.
