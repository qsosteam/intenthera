# Stack profiles / adapters — make "stack-neutral" operational (R3-H1 / R4-M2)

The skill's rules are language-agnostic; the **tools** that implement them are not. A **stack profile** binds the abstract verifier-minimum + contract-erosion patterns to concrete tools for one language. **Load the profile that matches the target package** (0.4). **No matching profile → restrict tiers / HOLD** — never run a behaviour-risky transform on a stack you can't actually verify.

## Adapter schema — every profile MUST supply
| Slot | What it provides |
|---|---|
| **formatter/parser** | Tier-0a semantic-structure/value and relevant generated-output comparison, not a mere successful parse |
| **symbol codemod** | symbol-aware rename/extract/inline (not text sed) |
| **test runner** | runs the unit's behaviour tests through the production path |
| **build/typecheck** | compile/type pass (health check, NOT behavioural proof) |
| **golden/differential runner** | capture + compare observable outputs (the characterization oracle) |
| **mutation method** | apply a locus-targeted mutation to prove the oracle goes red |
| **sandbox** | verified OS/process isolation (task-specific temporary home, env allowlist, bounded writable scratch/evidence, no host secrets/network) |
| **contract-erosion patterns** | the language's "lying cast / dropped check / widened type" tokens to grep in the 4.6 diff |
| **Tier-0a admission** | actual language/context equivalence comparison and safe output assumptions, excluding directives/text/import order |

## Worked profiles (extend per project; these are starting points, not exhaustive)

### TypeScript / JavaScript
- formatter `prettier` · codemod `ts-morph`/`jscodeshift` · tests `vitest`/`jest` · typecheck `tsc --noEmit` · golden behaviour snapshots via the test runner · mutation `stryker` · sandbox (container / `sandbox-exec`).
- **erosion patterns:** `as any` · `as unknown as` · `@ts-ignore` · `@ts-expect-error` · widened exported signature · removed Zod/schema validator · `!` non-null assertion added at a boundary.
- **Tier-0a candidates:** insignificant whitespace/layout. Quotes/trailing commas need actual semantic/value equivalence under the catalog gate; never automatically admit JSX/template text, directives or import-order changes.

### Python
- formatter `black` · lint/format `ruff` · codemod `libcst` · tests `pytest` · types `mypy` · golden via captured return/stdout · mutation `mutmut`/`cosmic-ray` · sandbox.
- **erosion patterns:** `# type: ignore` · `typing.cast(...)` · widening to `Any` · `except:`/`except Exception: pass` swallowing · removed validator/`assert`/pydantic check · mutable-default-arg introduced.
- **Tier-0a candidates:** insignificant whitespace within statements/layout. Quotes need semantic/value comparison. Exclude block-changing indentation, f-string contents, decorators and import order; a formatting label is not admission proof.

### Go
- formatter `gofmt`/`goimports` · **symbol codemod `gopls rename` + `gofmt -r` / `go/ast` rewrites** · tests `go test` · build/vet `go build`/`go vet` · golden via table tests / captured output · mutation `go-mutesting` · sandbox.
- **erosion patterns:** widening to `interface{}`/`any` · dropped `err` check (`_ = err`, ignored return) · removed validation · `//nolint` added at a boundary.
- **Tier-0a candidates:** insignificant whitespace/alignment. Verify the actual delta against catalog admission; the tool name alone is insufficient. Import sorting/removal and other behaviour-bearing edits meet their own oracle gates.

These are starting examples, not installed-tool, version-compatibility or sandbox receipts. Bind the receiving package's actual configured tools and allowed environment before execution. Other stacks need the same capability mapping or restricted admission; adding tooling still needs authority. Separately commissioned qualification uses authorized private synthetic fixtures; none are bundled with this runtime.
