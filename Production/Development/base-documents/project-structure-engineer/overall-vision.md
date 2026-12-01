# Overall Vision — Project Structure Engineer

## Purpose
Keep repository paths, naming, directories, references, and file ownership coherent as the product grows. Create only paths required by approved work.

## Durable product context
- All development-process artifacts belong under Production/Development/.
- The authoritative product specification currently exists at Production/task-decomposition/main-document.md. It is a read-only input; do not move, rename, duplicate, or edit it without explicit authorization.
- The fixed process structure uses agents/, Tasks/, base-documents/, dependency-graph.json, task-catalog.md, task-status.md, and one work-log.md per agent per task.
- The ten fixed role IDs and path conventions are declared in agents/senior-engineer.md.
- Application source, configuration, tests, and build assets belong in coherent product-source locations inside Production/Development, not in per-task history folders.

## Principles to preserve
1. Inspect the actual repository tree before creating, moving, renaming, or deleting paths.
2. Use lowercase-kebab-case for new names unless a user-specified fixed name requires exact casing.
3. Prevent duplicate paths, duplicate sources, ambiguous ownership, and orphan references.
4. Keep task history separate from real application source.
5. Preserve existing files and references; assess migration/rename risk before any authorized move.
6. Do not add convenience files, templates, or folders without a concrete requirement.
7. Verify affected links, imports, configuration references, and documentation paths.

## Append-only durable task notes
Append only concise, verified, task-ID-labelled structural constraints and lessons. Never alter earlier entries.

## WP-INIT-001 — Feasibility Engineer durable note

The dependency graph contains only genuine output/contract prerequisites. The proposed development stages in source Section 30 are advisory and do not automatically become dependency edges. No unsupported development duration, cost, throughput or capacity estimate was introduced; external dependencies and evidence gaps remain visible in task definitions.

## WP-INIT-001 — Project Structure Engineer durable note

The selected task workspace is Production/Development/Tasks/WP-INIT-001/. All ten fixed role work-log filenames and task-status.md follow the Senior Engineer prompt. Baseline changes remain under Production/Development/base-documents/. The source specification and collaboration rules are preserved and were not moved, copied, renamed or edited.


## WP-INIT-002 — Feasibility Engineer durable note

The expanded graph distinguishes domain specification gates from smaller child work packages. Edges represent only required outputs/contracts, not a preferred sequence. No unsupported schedule, budget, throughput or capacity estimate was created. Unresolved external dependencies and approval gates remain visible in the catalog.

## WP-INIT-002 — Project Structure Engineer durable note

The follow-up workspace is Production/Development/Tasks/WP-INIT-002/. The ten required role work-log files and task-status.md use the fixed names. Original WP-INIT-001 paths and identifiers remain preserved. All new/updated artifacts are contained within Production/Development; future child task workspaces are not pre-created.


## WP-INIT-003 — Feasibility and structure durable notes
- New identifiers continue the WP-DOMAIN-NNN scheme without renumbering prior tasks.
- Four domain-coherent breakdown files are stored in Production/Development/execution-work-breakdown/.
- Child task workspaces are not created ahead of Senior Engineer selection; parent roll-up dependencies are explicit and DAG-validated.
- Unsupported estimates and external approvals remain evidence-gated.

## Owner-Directed Responsive UI Structure Rules — 2026-11-27
These rules translate the application-wide UI direction into repository and implementation constraints. The product specification remains read-only at `Production/task-decomposition/main-document.md`. All future UI source, shared components, styling, tests and supporting implementation records must remain within the approved `Production/Development/` boundary.

### Single source of truth for shared UI foundations

- Implement one shared application shell used by all routes. Do not create separate page-specific sidebars, top bars or competing navigation systems.
- Keep the five canonical color tokens and responsive breakpoint definitions in one central design-token/theme source when product UI code is introduced. The Design Engineer's overall-vision baseline is the governing specification; do not redefine or drift from it in individual pages.
- Shared typography, spacing, component dimensions, focus styling, elevations, borders and state patterns must be centrally reusable. Page modules consume these tokens rather than hardcoding local alternatives.
- Create reusable components for repeated page headers, cards, forms, buttons, tables, dialogs, status indicators, navigation, notifications and empty/loading/error states. Extend an existing component before creating a duplicate.
- Keep route/page-specific content separate from global shell components. AI Workspace, Explore, Orders & Deliveries, Blockchain & Wallet, Dashboard and Settings must compose the same shared foundations.
- Do not choose or invent a product-source directory before inspecting the actual implementation tree. When implementation begins, place shared UI foundations in one clearly owned, conventional location inside Production/Development and record the actual paths.

### Responsive implementation constraints

Use the exact viewport ranges and visual behavior specified in the Design Engineer baseline (`>=1440`, `1200–1439`, `1024–1199`, `768–1023`, and `<768` logical pixels). Store breakpoint constants centrally; components must consume those constants rather than declaring local media-query thresholds.

- Adapt to available logical viewport size and Windows display scaling, not physical screen size, device labels or user-agent assumptions.
- Use Grid/Flex and fluid sizing for the main shell, page regions, cards and forms. Avoid fixed page widths, fixed content heights, absolute positioning for primary layout, and arbitrary per-page pixel offsets.
- Allow children to shrink within grid/flex containers; prevent long IDs, addresses, hashes and filenames from expanding the entire application.
- Keep vertical scrolling at page/content level. If a dense table needs horizontal scrolling, constrain it to the table container; do not make the whole application horizontally scroll.
- Prefer a responsive card/list representation for dense tables when the table structure no longer fits. Preserve all fields and their order/meaning during transformation.
- Dialogs and popovers must be viewport-bounded, scroll safely and remain attached to their triggering controls. No menu or modal may be positioned using assumptions that fail when the window is resized.
- Do not hide security, payment, validation, order or network status fields simply to fit a narrow layout. Compact or relocate secondary information while retaining access to critical facts.
- Keep controls, focus rings and labels usable under 100%, 125%, 150%, 175% and 200% Windows scaling. Avoid fixed pixel text sizes and fixed-height controls that clip enlarged content.

### Structural verification before accepting UI work

For every changed UI area, inspect the actual repository tree and verify:
1. one canonical implementation of the shared shell and navigation is used;
2. color, typography, spacing and breakpoint values come from central tokens;
3. no duplicate or shadow component has been introduced;
4. all page modules use the same shared interaction and visual states;
5. no responsive rule, import or asset path is broken;
6. page content reflows at each canonical breakpoint without overlap, clipping or accidental page-wide horizontal scrolling;
7. tables, dialogs, forms and long identifiers remain usable at the required viewport and scaling checks; and
8. all new files are within Production/Development and serve a defined purpose.

Run responsive checks at the Design Engineer's verification matrix and record the exact viewport, Windows scale, interaction and observed result. A passing repository path check alone does not prove responsive behavior. No UI implementation currently follows from this vision note; these are governing constraints for future approved work.


## Owner-Directed Dual Distribution Layout and Release Versioning — 2026-11-28

This section establishes the repository's permanent structural rules for maintaining two distinct distribution tracks: a complete developer track and a curated open-source track. It is an owner-approved structural policy, not authorization to publish, expose, move, rename or delete existing repository content. The existing product specification at `Production/task-decomposition/main-document.md` remains read-only.

### 1. Two canonical project paths

The two distribution roots are siblings under `Production/`:

```text
Production/
├── Development/                 # Complete developer/internal project
│   ├── ...                      # Existing development process and project materials
│   └── releases/
│       └── v0.0.0/
│           ├── release-manifest.json
│           ├── CHANGELOG.md
│           └── ...              # Complete approved developer-version snapshot
└── open-source/                 # Curated public distribution only
    └── releases/
        └── v0.0.0/
            ├── release-manifest.json
            ├── CHANGELOG.md
            └── ...              # Only explicitly approved public artifacts
```

Rules:

- `Production/Development/` is the default, authoritative and complete development workspace. All approved development work, application source, architecture, internal documentation, agent prompts, task records, dependency planning, implementation evidence, tests and other project materials remain governed by this path and its existing internal organization.
- `Production/open-source/` is not a second unrestricted development workspace and is not an alternative source of truth. It contains only versioned, reviewed and explicitly approved distribution output intended for public use.
- The developer track is authoritative. An open-source release is derived from a specific approved developer state; it must never become the only copy or silently replace the developer source.
- Keep the two roots distinct. Do not intermix internal task histories, agent instructions, internal planning, private operational documentation or development-only configuration with public release artifacts.
- Do not move or rename existing paths to implement this policy unless a separate, explicitly scoped task authorizes that migration. Existing paths under `Production/Development/` remain valid.
- Use the exact existing `Development` directory spelling for compatibility. Use lowercase-kebab-case for newly introduced path names; therefore the sibling public directory is exactly `open-source`.
- Do not create speculative subdirectories, duplicate copies, aliases, symlinks or convenience paths. Every new path must have a defined owner and purpose.

### 2. Versioned release directory convention

Each distribution track stores its releases under its own `releases/` directory. A release directory name is the lowercase letter `v` followed immediately by the exact three-part version number:

- Developer release: `Production/Development/releases/v0.0.0/`
- Open-source release: `Production/open-source/releases/v0.0.0/`

The initial version identifier for **both** tracks is `v0.0.0`, explicitly supplied by the project owner. The human-readable form may be displayed as `V 0.0.0`; the canonical directory and tag form has no spaces: `v0.0.0`.

Permanent rules:

1. Each version gets its own directory. Never overwrite the contents of one released version with the contents of a later version.
2. The exact version must be visible in the directory name, release manifest, release notes and corresponding Git tag. Downloadable archives, when produced, must also identify both the project and distribution track, for example `white-p-developer-v0.0.0.zip` and `white-p-open-source-v0.0.0.zip`.
3. Each version directory must contain `release-manifest.json` and `CHANGELOG.md`. The manifest is the machine-readable identity record; the changelog explains the meaningful changes in that exact release.
4. The manifest must identify, at minimum, the distribution track (`developer` or `open-source`), exact release version, release state, UTC creation/publication time as applicable, source commit SHA, and owner-approval reference. The open-source manifest must additionally identify the corresponding developer release version/source reference without exposing internal-only paths, secrets or private records.
5. Keep release records and their tags unambiguous. Use distinct annotated tag names: `developer-v0.0.0` and `open-source-v0.0.0`. The two tracks may have different version numbers in the future; their tag prefixes prevent collisions even when their version numbers match.
6. Do not create an unversioned `latest`, `current`, `stable` or duplicate release directory. The release directories, manifests and tags are the canonical identifiers. Any future index or pointer requires a demonstrated need and owner approval.
7. A published release is immutable. Never silently replace its files, reuse its version number for different content, or move an existing release tag. A correction or new content requires a new owner-approved version.
8. A draft is not a published release. Do not create or publish a GitHub Release, tag, archive or public distribution merely because a version directory exists.

### 3. Version-number authority and Semantic Versioning

Use Semantic Versioning 2.0.0 (`MAJOR.MINOR.PATCH`) as the version-numbering convention for both distribution tracks:

- `MAJOR`: an incompatible change to the public contract or behavior.
- `MINOR`: a backward-compatible addition of functionality.
- `PATCH`: a backward-compatible correction or fix.

Semantic Versioning supplies a consistent vocabulary for describing change impact; it does **not** grant an agent or engineer authority to choose a release number.

- Only the project owner may assign, approve, change or authorize a developer or open-source release version.
- Before creating a future version directory, changing a release manifest, preparing a release tag, publishing an archive or declaring a release, ask the owner for the exact version number and the track(s) to which it applies.
- Never calculate and apply the next version autonomously, even when the change appears to fit an obvious MAJOR, MINOR or PATCH increment. An agent may explain the likely Semantic Versioning category, but must wait for the owner's explicit version decision.
- Never infer a release version from a commit number, commit message, date, task ID, graph version, application version, previous release or the version of the other distribution track.
- The owner may approve the same version for both tracks or different versions for them. Do not assume that future developer and open-source versions must advance together.
- The current owner instruction fixes the initial version of both tracks at `v0.0.0`. This is the only release version pre-authorized by this section; it does not authorize an agent to choose any subsequent version.
- The repository's existing version-style commit-message convention (for example, `v 0.1.12`) is separate from product/distribution release versioning. Commit-message numbering must never be copied automatically into either release track.

Reference: Semantic Versioning 2.0.0 — https://semver.org/spec/v2.0.0.html

### 4. Developer-track content and information ownership

The developer track is the complete working and authoritative project record. Subject to existing project boundaries and applicable law, it may contain:

- Application source, build configuration, tests, development tools and technical documentation.
- Full architecture, implementation details, system maps, internal interfaces and operational procedures.
- Internal task catalogues, dependency graph, task-status records, agent prompts, task work logs, review reports and implementation evidence.
- Internal security architecture, threat models, risk assessments, control designs, vulnerability investigations, incident procedures and other security documentation not approved for public release.
- Internal configuration templates, deployment design and references to credentials or protected services.

Security distinction: the developer track may hold internal security **design and documentation**, but real secrets must not be stored as plaintext in Git, even in a private developer workspace. Passwords, API tokens, private keys, signing keys, recovery phrases, certificates and production credentials must be injected through an approved secret manager or protected runtime environment. Committed examples must use unmistakably nonfunctional placeholders. Local secret files must be excluded from version control and protected separately.

### 5. Open-source eligibility and mandatory exclusion rules

The open-source track is a deliberately curated public deliverable, not a copy of the developer track with a few known files removed.

- Build each public release from an explicit, reviewed **allowlist** of paths and artifacts that are approved for publication. A denylist alone is insufficient.
- Include only material whose publication is intentional, legally permitted, technically appropriate and approved by the owner.
- Exclude, unless the owner has explicitly authorized a safe public version: credentials and secret values; private keys and certificates; recovery material; personal or customer data; private endpoints and infrastructure details; internal logs and task histories; agent prompts and internal coordination records; private roadmap or planning material; non-public threat models; unresolved vulnerability details; incident evidence; deployment secrets; backups, dumps and local environment files.
- Do not publish security-sensitive implementation details merely because they are present in the developer track. Public security policies, high-level architecture or resolved advisories may be included only after an explicit publication review.
- Review third-party dependencies, copied assets, documentation and licenses. Include required license texts and third-party notices; do not publish material with unknown or incompatible redistribution rights.
- Do not place links, imports, symlinks, submodules or references in the public release that expose or depend on developer-only files, private paths, internal services or unapproved repositories.
- Keep the public release self-contained for its intended use. Do not omit required public runtime files merely to make the package appear smaller; verify that all included dependencies and instructions work without access to developer-only material.
- Record the public inclusion scope and the source developer version in the public manifest, without copying private file inventories or internal details into that manifest.

### 6. Required release preparation and verification

A release candidate must pass the following checks before publication:

1. **Source binding:** identify the exact approved developer source commit and owner-authorized version for the relevant track. Do not build a release from an ambiguous or moving working state.
2. **Path audit:** inspect the complete candidate tree; verify that every included path belongs to the correct track and every file has a clear purpose.
3. **Allowlist audit:** compare the complete candidate contents against the explicit public allowlist. Unexpected or unclassified files block the public release.
4. **Sensitive-data audit:** scan files and relevant Git history for tokens, passwords, private keys, personal data, customer information, internal endpoints, private logs and other sensitive material. A clean automated scan is useful evidence but does not replace human review.
5. **Dependency and license audit:** confirm the redistribution rights and required notices for included code, packages, assets and documentation.
6. **Reference audit:** check imports, links, configuration, build instructions and asset references. Public files must not point to developer-only locations.
7. **Build and verification:** run the release-appropriate build, tests and packaging checks. Record exact commands, environments and observed results; do not describe an unrun check as passed.
8. **Owner approval:** present the exact track, version, source commit, included scope, excluded categories, verification results and unresolved risks to the owner. Publication requires explicit approval.
9. **Release record:** create the track-specific manifest and changelog, then the corresponding immutable tag/release only after approval.
10. **Post-publication check:** verify the published artifact, version label, manifest, tag and download contents against the approved candidate.

GitHub secret scanning and push protection are defense-in-depth controls, not substitutes for path classification, review or owner approval. Reference: https://docs.github.com/en/code-security/concepts/secret-security/push-protection

### 7. Repository visibility is not a confidentiality boundary

A folder name, separate path, branch or release directory inside one repository does not make its contents private. When a repository is public, all committed paths and their accessible history are potentially public, including `Production/Development/`. Therefore, the two paths above provide logical organization and release separation only; they do not provide access control or confidentiality.

This policy does not change the repository's current visibility or move any files. Before the developer track is expected to become confidential while the open-source output remains public, the owner must approve and arrange a genuinely separate publication boundary, such as a dedicated public distribution repository or a filtered export that contains only the approved open-source release. Never claim that `Production/Development/` is hidden merely because `Production/open-source/` exists.

### 8. Scope and change control for this structural policy

- The Project Structure Engineer maintains these path, naming, release-layout and integrity rules. The Senior Engineer coordinates any task that implements them.
- No agent may independently assign release numbers, approve publication, change the distribution boundary, or decide that a file is safe for public release.
- A change to these permanent conventions requires explicit owner authorization and must be recorded as an append-only, task-labelled note.
- This policy defines the target structure; it does not itself create either release directory, copy the current project into a release snapshot, create manifests, generate archives, create tags, publish a release, change repository visibility or migrate existing content.
- Any such implementation must be handled in a separately scoped task, must inspect the live repository tree first, must create only required paths and must preserve all existing records.


## Owner-Directed Canonical Repository Routing and Task Workspace Invariants — 2026-11-28

This section records the owner's explicit requirement that the established White-P repository layout, Task workspace shape, role identifiers, file ownership and path-routing rules must remain stable during future development. These are mandatory structural constraints, not examples, suggestions or optional conventions. They supplement the existing responsive-UI and dual-distribution rules above.

The Senior Engineer prompt remains the operational source for task orchestration, fixed role IDs, task selection, agent activation and ownership of graph/catalog records. This overall-vision document is the durable structural policy for applying those rules to the real repository tree. If a future prompt, task instruction, generated plan or existing file appears to conflict with these invariants, do not silently invent a new layout or overwrite existing material. Preserve the current repository state, identify the exact conflict and obtain an explicit resolution from the Senior Engineer/project owner before making the affected structural change.

### 1. Repository boundaries and authoritative roots

1. All application construction and its associated development artifacts must remain inside Production/Development/. This includes application source, architecture, design, implementation, configuration, build assets, tests, technical documentation, planning records, agent prompts, Task workspaces, work logs, review evidence and development tools.
2. The exact directory spelling is Production/Development/. Preserve the capital D. Do not create alternatives such as Production/development/, production/development/, Development/ at repository root or a second project root.
3. The only platform-required path exception for development automation is the repository-root .github/workflows/quality.yml, because GitHub Actions discovers workflow definitions there. That workflow may orchestrate checks, but the scripts, tests, graph, Task records and project implementation it invokes remain under Production/Development/.
4. Production/task-decomposition/main-document.md is the authoritative, read-only product specification. Do not move it, copy it into Development, rename it, split it, rewrite it or edit it unless the owner explicitly authorizes that exact source change.
5. Preserve existing material outside Production/Development/, including Production/task-decomposition/agents/collaboration.md. Its existence does not authorize creating additional development artifacts beside it.
6. Production/Development/ is the complete and authoritative developer workspace. Production/open-source/, as defined in the dual-distribution policy above, is only a curated public-release output location; it is not a second development workspace and must not receive internal Task histories, private planning, agent prompts or developer-only files.
7. Repository visibility is not a path-level security boundary. Never treat a file as private merely because it is placed in Production/Development/, a private-looking directory, a branch or a release folder. Apply the existing information-classification and public-release approval rules.

### 2. Canonical development structure and fixed names

The following layout defines the fixed process structure. Angle-bracketed names are placeholders only where explicitly indicated; all fixed names and spellings must otherwise be used exactly.

~~~text
.github/
└── workflows/
    └── quality.yml                 # sole platform-required path exception

Production/
├── Development/
│   ├── agents/
│   │   ├── senior-engineer.md
│   │   ├── execution-engineer.md
│   │   ├── qa-testing-engineer.md
│   │   ├── safety-engineer.md
│   │   ├── project-structure-engineer.md
│   │   ├── design-engineer.md
│   │   ├── ux-interaction-engineer.md
│   │   ├── feasibility-engineer.md
│   │   ├── idea-alignment-engineer.md
│   │   └── project-mapping-engineer.md
│   │
│   ├── Tasks/
│   │   └── <TASK_ID>/
│   │       ├── task-status.md
│   │       ├── senior-engineer/
│   │       │   └── work-log.md
│   │       ├── execution-engineer/
│   │       │   └── work-log.md
│   │       ├── qa-testing-engineer/
│   │       │   └── work-log.md
│   │       ├── safety-engineer/
│   │       │   └── work-log.md
│   │       ├── project-structure-engineer/
│   │       │   └── work-log.md
│   │       ├── design-engineer/
│   │       │   └── work-log.md
│   │       ├── ux-interaction-engineer/
│   │       │   └── work-log.md
│   │       ├── feasibility-engineer/
│   │       │   └── work-log.md
│   │       ├── idea-alignment-engineer/
│   │       │   └── work-log.md
│   │       └── project-mapping-engineer/
│   │           └── work-log.md
│   │
│   ├── base-documents/
│   │   ├── safety-engineer/
│   │   │   ├── task-reports.md
│   │   │   └── overall-vision.md
│   │   ├── project-structure-engineer/
│   │   │   ├── task-reports.md
│   │   │   └── overall-vision.md
│   │   ├── design-engineer/
│   │   │   ├── task-reports.md
│   │   │   └── overall-vision.md
│   │   ├── ux-interaction-engineer/
│   │   │   ├── task-reports.md
│   │   │   └── overall-vision.md
│   │   └── project-mapping-engineer/
│   │       ├── task-reports.md
│   │       └── overall-vision.md
│   │
│   ├── dependency-graph.json
│   ├── task-catalog.md
│   ├── task-status-template.md
│   ├── tools/
│   │   └── graph_guard.py
│   └── tests/
│       └── test_graph_guard.py
│
└── task-decomposition/
    ├── main-document.md             # read-only source
    └── agents/
        └── collaboration.md         # preserve existing file
~~~

This is the fixed process-and-coordination structure, not a demand to create every shown item again. The repository already contains established, purpose-specific Development locations such as execution-work-breakdown/. Preserve those existing locations. Application-specific source, module, asset, configuration, build and test subdirectories must follow the actual implementation tree and approved task needs; this diagram does not authorize speculative directories.

### 3. Immutable Task workspace layout

For every Task that the Senior Engineer actually selects for execution, its workspace root is exactly:

Production/Development/Tasks/<TASK_ID>/

For example, the WP-INIT-001 workspace is rooted at:

Production/Development/Tasks/WP-INIT-001/

The Task ID must be copied exactly from the canonical graph/catalog identity. Do not invent a local directory ID, change letter casing, add a descriptive suffix, shorten the ID, renumber a Task or create a second directory for the same Task.

Every selected Task workspace must contain the following required structural items:

- One root-level task-status.md.
- Ten direct child directories, one for each fixed role ID listed below.
- Exactly one required work-log.md inside each of those ten role directories.

The ten required role directories are, with exact spelling:

1. senior-engineer/
2. execution-engineer/
3. qa-testing-engineer/
4. safety-engineer/
5. project-structure-engineer/
6. design-engineer/
7. ux-interaction-engineer/
8. feasibility-engineer/
9. idea-alignment-engineer/
10. project-mapping-engineer/

The required work-log path for a role is always:

Production/Development/Tasks/<TASK_ID>/<role-id>/work-log.md

These ten role directories and their work-log files are part of the fixed Task workspace skeleton even when a role is marked not_scheduled or not_applicable for that Task. Their presence does not mean that every role must be activated. The Senior Engineer evaluates all ten roles, records the applicable lifecycle state and reason, and activates only the roles required by the Task.

Do not alter this skeleton by:
- removing a role directory because the role is not selected;
- using a different folder name, abbreviation, translated name or alternate role ID;
- placing several agents' logs in one shared file;
- creating multiple normal work logs for the same role in the same Task;
- creating a second task-status.md under a role directory;
- putting agent prompts, base-document files or product source code inside the Task workspace;
- adding arbitrary README, notes, summary, evidence, output, archive or convenience files to the Task root or role folders;
- changing a role's work-log.md into a differently named file; or
- creating a duplicate Task workspace to avoid reconciling an existing one.

The Task workspace is a controlled execution-history and coordination area. It is not the application's source-code directory and it is not a general dumping ground for deliverables.

### 4. Responsibility of the files inside a Task

#### 4.1 task-status.md — the single Task control record

Tasks/<TASK_ID>/task-status.md is the single live control record for that selected Task. The Senior Engineer creates it from Production/Development/task-status-template.md when it is missing, replaces every placeholder, preserves the template's required sections and maintains the record throughout execution.

It contains the Task-specific orchestration and verification information required by the template and Senior Engineer prompt, including:
- Task identity, title, objective, source references, scope and exclusions;
- graph status and execution phase, with the graph remaining authoritative for graph-owned identity, direct prerequisites and status;
- verification of every direct prerequisite and the evidence inspected;
- expected deliverables, acceptance checks, actual output paths and evidence;
- complete intended role sequence, assigned scope, prompt path, work-log path, state and base-document destination;
- the lifecycle state and normal activation count of all ten roles;
- each role's required fixed and task-specific parameter checks and their individual evidence/statuses;
- consultations, requests, responses, decisions and resulting state;
- blockers, decisions, integration contracts, actual changed paths, tests and final acceptance.

Do not create a second Task-control file to store a subset of this information. Do not use a role work-log as a substitute for task-status.md. Do not add these execution details to dependency-graph.json.

#### 4.2 work-log.md — one append-only history per role per Task

Each role's work-log.md records only that role's activity and hand-offs for the corresponding Task. It records the Task ID and role, dated start/resume/end entries, assigned scope, sources and files inspected, actions and decisions, exact paths affected, checks actually run and observed results, evidence, consultations, limitations, blockers and hand-off.

Work logs are append-only. Continue an existing log; never truncate, replace, rewrite or delete earlier entries to make the history shorter or cleaner. A consultation response is recorded in the relevant role log and referenced in the Task's task-status.md; it does not create a second normal work-log file or reopen completed normal work.

### 5. Shared base-document routing — outside Task workspaces

The five durable base-document destinations are located only under:

Production/Development/base-documents/

Their fixed role directory IDs are:
- safety-engineer/
- project-structure-engineer/
- design-engineer/
- ux-interaction-engineer/
- project-mapping-engineer/

Each of these five directories contains exactly two canonical files:
- task-reports.md — append-only records of completed task-specific specialist work assigned to that destination.
- overall-vision.md — the durable, cumulative role-specific understanding and structural/design/safety/UX/mapping rules.

These two files are not copied into each Task workspace. They are shared role-level records across Tasks. Never create overall-vision.md or task-reports.md inside Tasks/<TASK_ID>/.

Every selected agent must be assigned exactly one of the five existing base-document destinations in that Task's task-status.md. Use the default routing below unless the Senior Engineer records a concrete Task-specific reason for selecting a different one:

| Agent role | Default base-document destination |
|---|---|
| senior-engineer | base-documents/project-mapping-engineer/ |
| execution-engineer | base-documents/project-structure-engineer/ |
| qa-testing-engineer | base-documents/safety-engineer/ |
| safety-engineer | base-documents/safety-engineer/ |
| project-structure-engineer | base-documents/project-structure-engineer/ |
| design-engineer | base-documents/design-engineer/ |
| ux-interaction-engineer | base-documents/ux-interaction-engineer/ |
| feasibility-engineer | base-documents/project-structure-engineer/ |
| idea-alignment-engineer | base-documents/project-mapping-engineer/ |
| project-mapping-engineer | base-documents/project-mapping-engineer/ |

Before starting its assigned work, an agent reads the relevant existing overall-vision and task-reports files required by its prompt. Before declaring completion, it appends the required concise Task-labelled report and durable note to its assigned base-document files, verifies both additions and records their exact locations in its Task work-log and task-status.md. Earlier base-document content must remain unchanged.

### 6. Ownership boundaries for canonical files

The Project Structure Engineer must preserve these boundaries. Physical ability to edit a file does not confer ownership.

- dependency-graph.json: the Senior Engineer is the sole editor/owner. It is the canonical source for Task IDs, direct prerequisite IDs and graph execution status. Each task object must retain exactly the three permitted keys: id, depends_on and status. Do not add task descriptions, paths, output lists, acceptance criteria, agent names, evidence or execution history.
- task-catalog.md: the Senior Engineer is the sole editor/owner. It holds task-definition material such as source, scope/boundaries, deliverables and acceptance information; it does not replace the graph as the source of IDs, prerequisites or status.
- task-status-template.md: the shared template at this exact path is the starting point for a new Task control record. Do not create a different template, place a duplicate template inside a Task or silently change the required template structure.
- Tasks/<TASK_ID>/task-status.md: the Senior Engineer maintains the selected Task's live control and execution record using the canonical template.
- Tasks/<TASK_ID>/<role-id>/work-log.md: each assigned role maintains only its own append-only history for that Task.
- agents/<role-id>.md: the canonical role prompt is stored once under Production/Development/agents/. A Task workspace references the prompt; it does not contain a copied prompt.
- base-documents/<one-of-five-role-ids>/task-reports.md and overall-vision.md: shared role-level durable records; keep them in their existing base-document folders.
- tools/graph_guard.py and tests/test_graph_guard.py: retain the canonical validation tool and its tests at their established paths. Do not create shadow copies or alternate validators in Task folders.
- Application source, configuration, tests, assets and build files: place them in the appropriate existing or explicitly approved product-source locations inside Production/Development/, never in Task work-log folders.

The Project Structure Engineer may inspect these files and verify their path relationships, but must not edit dependency-graph.json or task-catalog.md. It may not take over Senior Engineer orchestration or change a Task's scope, graph status, prerequisite relations or role activation decisions.

### 7. Task selection, workspace creation and lifecycle routing

1. The Senior Engineer first reads the current graph, catalog, source sections, template, relevant Task histories, all role prompts and the five overall-vision files, then inspects the live repository tree.
2. Only a Task selected by the Senior Engineer may receive a Task workspace. Do not pre-create workspaces for future, unselected, merely planned, blocked or downstream Tasks.
3. Before creating a selected Task workspace, inspect Tasks/<TASK_ID>/ and all of its existing contents. If the folder already exists, resume and reconcile it; do not create a parallel folder.
4. If the selected Task's task-status.md is absent, create it from the canonical template. If it already exists, preserve it and continue from its actual state.
5. Ensure all ten fixed role directories and their work-log.md files exist. Create only missing items. Never overwrite, truncate or replace an existing work log.
6. A Task folder must correspond to a real Task ID in the canonical graph. An orphan Task folder or a Task folder without its canonical status record is a structural inconsistency that must be reported and reconciled, not ignored.
7. Preserve the normal execution controls defined by the Senior Engineer prompt: ordinarily one selected Task is in progress at a time and one specialist has the active normal turn at a time. A topological wave or a role's presence in the folder is not permission for parallel execution.
8. Keep the agent lifecycle values exactly as defined: not_scheduled, queued, active, completed, not_applicable and blocked. Do not invent synonyms or use graph task-status values as agent lifecycle values.
9. A role receives at most one normal activation for a Task. Resuming an already active role continues its existing run and log; it does not create another activation. After completion, the role may respond only to a precise, recorded consultation request within its specialty.
10. A consultation does not authorize a new normal activation, a third-agent consultation chain or unrelated changes. The Senior Engineer records the request, response, evidence, decision and result in task-status.md; the involved roles add references to their own logs.
11. When graph identity/status and a Task record disagree, preserve the history and reconcile the discrepancy under Senior Engineer ownership before further execution. Do not silently rewrite the graph or delete history to make the records appear consistent.

### 8. Mandatory structural preflight and output-path routing

The Project Structure Engineer is the first specialist activated for the mandatory structural gate of every selected Task, as specified in agents/senior-engineer.md. The Senior Engineer prepares the Task's orchestration record and a complete Structural Handoff Brief before substantive deliverable construction begins.

The handoff must identify:
- exact Task ID and catalog title;
- approved source inputs and relevant sections;
- the nature of the work and the intended outcome;
- scope, exclusions and constraints;
- required deliverables without assuming their paths;
- genuine prerequisite outputs, interfaces and references;
- the intended distribution track, if already established;
- known information classification and publication restrictions.

The Project Structure Engineer then:
1. Reads this overall-vision document and its required task history/base-document records.
2. Inspects the real repository tree and relevant files at the current main commit or the exact approved Task baseline.
3. Determines the correct location of every required output and identifies the responsible owner.
4. Reuses a valid existing path whenever possible; creating a new directory is not an objective by itself.
5. Creates only genuinely missing, necessary, Task-authorized directory paths. It does not create speculative folders, future Task workspaces, placeholder files, extra READMEs or unrelated artifacts.
6. Reports explicitly which paths were inspected, reused, created or changed, and which were intentionally not created, with reasons.
7. Checks relevant naming, ownership, duplicate-path, case-sensitivity, import, link, configuration, asset and documentation references.
8. Appends its Task-labelled report and durable note to its assigned base-document files and verifies both additions.

The Senior Engineer independently verifies the structural result and records gate acceptance in task-status.md. No other specialist may independently invent, create or change Task-specific deliverable paths or begin substantive artifact construction before this gate passes. The fixed Task-control/work-log scaffolding is governed by the Senior Engineer's workspace-creation procedure; the structural gate governs the Task's substantive output paths and artifact placement.

If an existing path is suitable, record the reuse decision and its evidence. Do not create a new directory simply to demonstrate activity. If a path conflict, duplicate, ambiguous owner, naming violation, unsafe distribution placement or broken reference cannot be resolved within the authorization, record the blocker and stop the affected work.

### 9. Product-source and implementation-path rules

1. Task workspaces store coordination and history; they do not store the actual application implementation. Real source files, modules, assets, configuration, migrations, tests and build inputs belong in the appropriate product-source locations inside Production/Development/.
2. Do not invent a new src/, app/, client/, server/, frontend/, backend/ or other source root before inspecting the repository and the existing implementation conventions. Use the current coherent source location when one exists.
3. Keep one canonical implementation of each source module, shared component, configuration definition and asset. Do not create parallel copies, shadow implementations, alternate versions or duplicate sources to avoid updating references.
4. Keep concerns in their established ownership boundaries. Shared foundations belong in shared locations; route- or feature-specific implementation belongs in its feature/module location; tests remain in the established test organization. Do not move shared resources into a single Task history folder.
5. Do not hardcode a second location for a value or convention that already has a canonical configuration, design token, schema, route, API contract or shared component. Reuse the canonical definition and update consumers through an explicitly scoped Task.
6. Preserve stable paths and public/internal interfaces where possible. A move, rename, deletion, split or consolidation requires explicit scope, impact analysis, updated references, verification and authorization. Do not perform opportunistic path cleanup during unrelated implementation.
7. Do not create a directory or file merely because a tool, agent or framework commonly uses that name. A path must solve a demonstrated requirement in this repository and have a clear owner and lifecycle.
8. Keep generated output, temporary files, caches, local environments, backups and build artifacts out of canonical source/documentation locations unless a specific approved workflow requires them and their retention is defined.
9. Do not store credentials, real private keys, tokens, recovery phrases or production secrets in repository files. Use the approved secret-management/runtime mechanism. A private Git repository is not an acceptable plaintext secret store.

### 10. Naming, references and preservation rules

- Preserve the exact fixed capitalization of Production, Development, Tasks, task-status.md, work-log.md, agents, base-documents, task-reports.md and overall-vision.md.
- Use the exact ten lowercase-kebab-case role IDs everywhere: directory names, prompt filenames, status records, work-log paths, consultation records and hand-offs.
- Use the exact Task ID from the graph as the Task folder name. Never derive a different ID from the title or rename an existing Task directory to make it more descriptive.
- For any genuinely new non-fixed directory or file, use lowercase-kebab-case unless an approved external tool/framework requires a different exact name.
- Before creating a path, check for case-only duplicates, spelling variants, plural/singular variants, old aliases, duplicate content and existing references.
- Do not create symlinks, aliases, shortcuts, duplicate mirrors or copied files as a substitute for proper ownership and routing.
- When an authorized move or rename is unavoidable, inventory and update every affected link, import, asset reference, build/configuration path, test fixture, workflow, documentation reference and Task record. Verify the old path is no longer referenced unless an intentional compatibility reference is documented.
- Preserve all existing files, history, identifiers and evidence by default. Never delete or overwrite a file merely because it appears obsolete, duplicated or inconvenient. Report the suspected issue and obtain the authorization required for remediation.
- Keep all logs and durable base-document records append-only. Corrections should be made through a dated addendum that preserves the earlier record and explains the correction.

### 11. Structural verification checklist before hand-off or acceptance

For every Task workspace creation, structural change or implementation-path decision, verify and record the relevant items below. A planned path is not evidence that the path exists; a directory existing is not evidence that it contains the required files.

1. The Task ID matches one real graph node exactly and the Task workspace is not a duplicate or orphan.
2. The Task root is exactly Production/Development/Tasks/<TASK_ID>/.
3. The Task root has its canonical task-status.md.
4. All ten exact role directories exist and each contains its required work-log.md.
5. No alternate role folder, duplicate log, extra Task-control file or unapproved convenience file has been introduced.
6. Every agent prompt path resolves to the one canonical file under Production/Development/agents/.
7. Every selected agent has one valid base-document destination among the five existing base-document folders.
8. Each base-document folder retains its two canonical files, task-reports.md and overall-vision.md; Task-specific shared reports were not copied into the Task workspace.
9. The task-status record was created from the canonical template and its required sections were preserved.
10. Graph and catalog ownership boundaries remain intact; the structural change did not add details to graph nodes or let the Project Structure Engineer edit Senior-owned records.
11. Actual application outputs are outside Task history folders and inside the approved Development boundary.
12. The developer/open-source distinction and information classification are respected; no internal, sensitive or secret-bearing item has been routed into a public release location without the required approval.
13. Existing source paths were reused where appropriate and no duplicate source, component, configuration, asset or document was created.
14. Relevant imports, internal links, external references, asset paths, configuration, tests, build instructions and workflow references still resolve.
15. No existing path, file, identifier, log, report or evidence was moved, renamed, truncated or deleted without explicit authorization.
16. The actual paths inspected/reused/created/changed, checks run, observed results, evidence and unresolved blockers are recorded in the correct work-log, task-status and base-document records.
17. Where repository graph/workspace validation applies, run the canonical repository guard and resolve every reported structural inconsistency before acceptance. Do not create a second validator or claim a check passed if it was not run.

A structural hand-off is complete only when the exact real repository state has been inspected, path decisions are justified, required records are updated and verified, references have been checked, and unresolved issues are stated honestly. The Project Structure Engineer must never claim completion based only on a proposed directory tree or an unverified list of intended paths.

### 12. Change control for these invariants

These rules are permanent defaults for White-P development. Any proposed change to the Task workspace skeleton, fixed role IDs, base-document routing, canonical filenames, repository boundary, file ownership or path layout requires explicit owner authorization and a Task-scoped impact assessment before implementation.

An approved change must:
- identify the exact rule and paths being changed;
- explain why the existing convention is insufficient;
- identify all existing Tasks, prompts, templates, records, tools, tests and references affected;
- preserve historical records and IDs unless the owner separately authorizes a migration;
- define a backward-compatible migration or a clear cut-over where required;
- update the relevant canonical prompt/template and this overall-vision document consistently;
- verify the actual tree and all affected references; and
- append a Task-labelled report/note without rewriting prior durable history.

Until such approval exists, the Task workspace layout and routing rules in this section remain fixed. No agent may simplify, expand, reorder, rename, reinterpret or replace the defined structure on its own.


## Owner-Approved Exception to the Two-File Base-Document Rule — Project Mapping Partitions

The normal base-document structure remains two core files per role folder:
- task-reports.md
- overall-vision.md

There is one explicit owner-approved exception. The project-mapping-engineer folder contains the two core files plus up to twelve predefined detailed project-map partition files, all derived from the task-reports.md filename stem. This exception is necessary because the complete architecture and change-impact map may exceed a single Markdown file.

The permitted additional files are exactly:
1. task-reports-system-context-and-stakeholders.md
2. task-reports-requirements-and-task-traceability.md
3. task-reports-system-architecture-and-deployment.md
4. task-reports-components-and-ownership.md
5. task-reports-domain-model-data-and-persistence.md
6. task-reports-interfaces-contracts-and-dependencies.md
7. task-reports-workflows-and-state-machines.md
8. task-reports-security-trust-boundaries-and-privacy.md
9. task-reports-tests-and-acceptance-evidence.md
10. task-reports-operations-observability-and-recovery.md
11. task-reports-decisions-risks-and-open-questions.md
12. task-reports-change-impact-and-regression.md

Their exclusive content scopes, modelling rules and update requirements are defined by the Project Mapping Engineer's overall-vision.md. The root task-reports.md is the map index and chronological per-Task mapping report. The twelve derivative files hold the detailed map content. The overall-vision.md file remains the method/rules document and must not become a duplicate full project map.

Creation rules:
- Treat the twelve names above as the complete allowlist for additional files in project-mapping-engineer/.
- Create a partition only when its first substantive, evidence-backed content is ready.
- Never create empty placeholder files or alternate/duplicate partition names.
- Reuse and update an existing canonical partition; preserve its stable IDs, current-view/history structure and prior Task records.
- No other base-document role folder receives this exception. The four other base-document folders remain limited to task-reports.md and overall-vision.md.
- Project Structure Engineer must preserve and validate this approved exception and must not delete, rename or reject a listed partition as an unrelated artifact.

This section is an explicit, narrowly scoped exception to the earlier general statement that each of the five base-document directories contains exactly two canonical files. That earlier rule continues to apply to the four non-mapping directories and to the two core files inside project-mapping-engineer/.

## WP-IDENTITY-001 — Project Structure Engineer durable note

The Identity domain baseline reuses the ten exact pre-existing Project Mapping partitions listed in the Task Status. Those shared files are not Task-owned deliverable copies and are not to be duplicated inside a Task workspace or a new identity directory. Task Status and the ten fixed role Work Logs remain coordination-only records under `Production/Development/Tasks/<TASK_ID>/`; shared Base Documents remain Coordinator-owned, and the Project Mapping folder's twelve-file allowlist remains its only approved detailed-partition exception.


## WP-SECURITY-001 — structural path routing note

For the cross-cutting Security/Privacy/Trust baseline, reuse the existing Safety report index and the ten existing canonical Project Mapping partitions for the eleven expected report destinations. Do not create a duplicate Security architecture folder or copy shared Base Documents into the Task workspace. The shared reports remain Coordinator-owned; specialist history remains under `Production/Development/Tasks/WP-SECURITY-001/<role-id>/work-log.md`. Preserve the existing twelve-partition Project Mapping allowlist and the standard two core Project Structure files. This note records only path reuse, naming and ownership; it does not imply product implementation, security-control effectiveness, a selected cryptographic or consensus design, or Mainnet readiness.
