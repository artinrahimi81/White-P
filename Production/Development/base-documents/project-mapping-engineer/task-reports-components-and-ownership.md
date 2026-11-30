# Components and Ownership — WHITE-P

> Current authority: this file is one of the canonical Project Mapping partitions indexed by `task-reports.md`. Its stable MAP identifiers are documentation references. This partition is the current map view for its subject; no separate project-wide architecture document is required.


## Historical map update MAP-WP-ARCH-001-001 — stable origin identifier retained
- Historical provenance: initial project-wide mapping pass; see the append-only root report.
- Task Base: 01df7fc76be4bb6801b38649033830ee6a94ce48
- Current architecture authority: the twelve canonical Project Mapping partitions indexed by task-reports.md.
- Candidate: 4e56479a31a72becd2c1b6d747f9023b4c841b39

## Ownership semantics

The components below are logical responsibility areas derived from the source, Catalog and Team Registry. A named Team is an expected domain owner, not proof that a source module, API, service or Contract already exists. UI ownership and authoritative data/behavior ownership must remain distinct.

## Component registry

| Map ID | Logical component | Responsibility | Expected owner | State |
|---|---|---|---|---|
| MAP-WP-ARCH-001-CMP-001 | Windows Desktop Application | User-facing product entry and lifecycle | Team 01 | approved_planned |
| MAP-WP-ARCH-001-CMP-002 | Shared Application Shell | Shared window frame, navigation and top-bar context | Team 01 | approved_planned |
| MAP-WP-ARCH-001-CMP-003 | AI Workspace UI | Local inference, network create/join and AI task presentation | Team 01 UI; Team 02 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-004 | Explore UI | Service discovery, search/filter and details | Team 01 UI; Team 03 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-005 | Orders & Deliveries UI | Order, delivery, feedback and dispute presentation | Team 01 UI; Team 03 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-006 | Blockchain & Wallet UI | Wallet, transactions, validator and verification views | Team 01 UI; Team 04 capability | approved_planned |
| MAP-WP-ARCH-001-CMP-007 | Settings UI | Account, security, privacy, notification and application preferences | Team 01 UI; underlying owner varies | approved_planned |
| MAP-WP-ARCH-001-CMP-008 | Model Catalogue and Licence Metadata | Exact model/version metadata and licensing/provenance information | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-009 | Local Model Runtime | Local model load and inference execution | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-010 | Compute Network Control Plane | Network identity/configuration, node admission, scheduling and management state | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-011 | Model Partition Manager | Maps ordered model layers/blocks to pipeline stages | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-012 | Distributed Model Runtime | Executes assigned stages and transfers intermediate results | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-013 | Compute Node | Participates in AI computation under a node identity | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-014 | Backup Node Management | Handles backup-node capability and failure continuity | Team 02 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-015 | Service / Defined Task Domain | Provider-defined offering and customer input boundary | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-016 | Identity and Account Domain | User identity and authorization for platform workflows | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-017 | Marketplace and Order Domain | Service listing, customer request, order lifecycle and payment coordination | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-018 | Private Delivery Domain | File manifest, protected storage reference and customer authorization | Team 03 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-019 | Blockchain Core and P2P | Ledger, blocks, peer communication and protocol state | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-020 | Transaction and Consensus Domain | Transaction validation, consensus and finality rules | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-021 | Native Asset and Wallet Domain | Addresses, key lifecycle, signing, balances and recovery | Team 04 expected; custody decision by owner | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-022 | Blockchain Full Node | Maintains and validates ledger state | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-023 | Blockchain Validator | Participates in consensus under a separate role identity | Team 04 expected | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-024 | AI Task Verification Domain | Reviews order-linked evidence and signs a verification result | Team 04 expected; evidence originates in Team 03 | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-025 | Reputation and Settlement Domain | Settlement record, Reputation allocation, reward/fee accounting | Team 03 and Team 04 boundary; split unresolved | source_defined / unknown implementation |
| MAP-WP-ARCH-001-CMP-026 | Explorer and Read-facing Chain Data | Exposes chain/transaction and validator information | Team 04 expected | source_defined / unknown implementation |

## Shared Windows application shell and information architecture

### One application-wide shell

All product destinations use one shared application shell. Page modules provide their own content; they do not create competing sidebars or top bars.

| Shared element | Responsibility |
|---|---|
| Application Shell | Owns the shared window frame, navigation region, top bar and main content region |
| Navigation Sidebar | Provides stable access to product destinations |
| Top Bar | Presents page title, breadcrumbs where useful, Internet Status, Blockchain Synchronization Status, Wallet Balance, Notifications and Account Menu |
| Network Selector | Appears when multiple networks are active; it must not be presented as meaningful when no selection context exists |
| Main Content Area | Hosts the active page and its scoped controls, state and supporting detail |

Internet connectivity, blockchain synchronization and AI-compute network status are distinct conditions. A single generic “online” indicator must not hide these differences.

### Global product destinations

| Destination | Source-defined pages or capabilities | Boundary |
|---|---|---|
| Dashboard | Overview, Account Overview, AI Overview, Orders Overview, Recent Activity and Quick Actions | Cross-cutting operational view; it does not own the underlying domain state |
| AI Workspace | Run Model Locally, Create a Network, Join an Existing Network, Defined Tasks, Completed Tasks History and Rewards | Presents AI journeys; model execution and node scheduling remain Team 02 responsibilities |
| Explore | Discover Services, Categories, Search and Filters, Service Detail and Continue/Input flow | Presents discovery/selection; authoritative service listing, identity and payment remain platform responsibilities |
| Orders & Deliveries | My Orders, Incoming Orders, Deliveries, Disputes, order lifecycle and delivery history | Presents lifecycle state; authoritative order, payment and file-access behavior belongs to the owning platform domains |
| Blockchain & Wallet | Overview, Wallet, Send, Receive, Transaction History, Reputation, Reputation Bonds, Validator Center, Task Verification Center, Coin Rules and Blockchain Explorer | Presents chain/wallet/verification information; it does not invent chain finality or signing results |
| Settings | Account, Security, Wallet Security, Notifications, Privacy, Storage and Application Preferences | Presents controls; a backend setting is not shown as persisted until the responsible service confirms it |

Dashboard and Orders & Deliveries are cross-cutting operational destinations. They complement the four primary areas; they do not replace them.

### UI module and shared-capability boundaries

- The shared shell owns global navigation, top-bar context and global interaction primitives.
- AI Workspace owns presentation of local and distributed AI journeys; it does not own model execution or node scheduling.
- Explore owns service discovery and selection presentation; it does not own authoritative service listing, customer identity or payment state.
- Orders & Deliveries presents order/delivery/feedback/dispute state; authoritative order, payment and file-access behavior belongs to the owning platform domains.
- Blockchain & Wallet presents ledger, wallet, transaction, validator and verification views; it does not invent chain finality or signing results.
- Settings presents account and preference controls; it cannot imply that a backend setting has persisted before the responsible service confirms it.
- Shared forms, tables, dialogs, status indicators, notifications, empty/loading/error views and confirmation surfaces use one consistent application-wide component language.

### Page state and feedback invariants

Where relevant, every interactive page/component defines initial/loading, ready, empty, in-progress, success, warning, recoverable-error, blocking-error, disabled, cancelled, timed-out and retry/resume states. In particular:
- “No items exist” is distinct from “data unavailable”.
- Success appears only after the responsible operation has actually succeeded.
- Validation and authorization failures remain distinguishable.
- Offline, timeout, interruption, stale data and partial availability are explicit.
- Cancellation and recovery behavior are described before implementation.
- Unknown operation outcome remains unknown/pending, not failed or successful.
- A retry is not encouraged when the prior remote operation may have succeeded and a duplicate payment, signing, upload or settlement could result.
- User feedback explains what happened, what the system is doing now and what the user can safely do next.

### Canonical visual language

The current Design Engineer baseline defines exactly five canonical UI colors. This is a design constraint, not evidence that screens have passed visual or contrast testing.

| Token | HEX | Intended use |
|---|---|---|
| Primary Blue | `#2563EB` | Primary actions, selected navigation, links, focus indicators, active controls and key interactive emphasis |
| Deep Navy | `#0F172A` | Main headings, primary body text, high-emphasis icons and dark text surfaces |
| Slate Gray | `#64748B` | Secondary text, metadata, subdued icons, outlines and dividers |
| Soft Gray | `#F1F5F9` | Application canvas, grouped background regions and subtle neutral surfaces |
| White | `#FFFFFF` | Cards, forms, dialogs, menus and elevated content surfaces |

Opacity variants may derive from these five colors without introducing another hue. Do not add independent hues or unrelated gradients without an authorized change. State is never communicated by color alone: text, iconography and/or shape must also distinguish success, warning, error, pending, disabled and destructive states. Actual text/background contrast must be checked during implementation.

The Design Engineer baseline also defines a Windows-friendly Segoe UI/system-UI fallback, 4/8/12/16/24/32 spacing scale, consistent control heights and consistent corner/border treatment. Visual hierarchy must not obscure operational information. The detailed source is [Design Engineer overall vision](../design-engineer/overall-vision.md).

### Responsive layout and Windows scaling

Responsive behavior is based on logical viewport width (effective CSS/device-independent pixels), not physical monitor resolution. The same page reflows on resize, maximize, restore and snap.

| Logical viewport width | Layout mode | Required behavior |
|---|---|---|
| `>= 1440 px` | Wide desktop | Expanded 256 px sidebar; flexible multi-column content; up to four summary cards only while readable |
| `1200–1439 px` | Standard desktop | Expanded 256 px sidebar; normally two or three columns; prevent cramped cards/forms |
| `1024–1199 px` | Compact desktop | 72 px icon rail with accessible labels/tooltips; at most two columns; move noncritical Top Bar items into menus |
| `768–1023 px` | Narrow window | Accessible navigation drawer; one column by default; wrap/relocate secondary Top Bar items |
| `< 768 px` | Very narrow fallback | Single-column flow and overlay navigation; stack cards/fields; keep every action reachable |

Additional requirements:
- 800 × 600 logical pixels is the minimum recommended usable-window target, not permission to clip content below it.
- Support Windows display scaling at 100%, 125%, 150%, 175% and 200%; dimensions, typography and hit areas scale in logical units.
- Prevent long IDs, addresses, filenames, model names and transaction hashes from forcing the entire page wider.
- Avoid fixed content heights and page/card/form/dialog widths that prevent fit; allow vertical scrolling.
- Prevent accidental page-wide horizontal scroll. If a truly wide table requires it, confine scrolling to that table and preserve key identifier/status columns.
- Convert dense tables to structured cards/key-value rows only when meaning is preserved; never hide financial, security, order or validation facts to fit.
- Forms stack into one column unless a two-column layout remains clear and usable.
- Dialogs and menus remain within the viewport, have bounded maximum height and scroll internally as needed.
- Charts, network maps and node lists must reflow or provide local scroll/zoom without hiding legends or critical status.
- Responsive pressure is not solved by making text or controls illegibly small.

### Accessibility and high-consequence interaction

The baseline requires consistent terminology, readable labels, visible keyboard focus, keyboard-reachable navigation/actions, predictable dialog focus, sufficient contrast for actual foreground/background pairs, readable scaling and preservation of critical information as the window narrows. Essential information must not be available only on hover. Screen-reader semantics, tab order, focus restoration and high-consequence confirmation behavior are implementation verification obligations.

For wallet/financial actions, the review surface must expose the full recipient address, selected network, amount, network fee and total before signing/submission. Available, Locked, Pending, Unbonding and Finalized balances/states must not be visually interchangeable. Pending is never presented as final.

The design verification matrix requires checks at 1024×768, 1280×720, 1366×768, 1920×1080, 2560×1440 and 3440×1440, with representative Windows scaling and resizing/snapped-window states. These remain specifications until actual UI results are recorded.

## Team boundary summary

| Team | Expected responsibility | Explicit non-ownership boundary |
|---|---|---|
| Team 01 — Application & UX | Application shell, Windows lifecycle, navigation, UI state and user journeys | Does not define compute runtime, platform payment/data services or blockchain protocol internals |
| Team 02 — AI & Distributed Computing | Model provenance, local execution, compute nodes, Pipeline Parallelism, scheduling, node communication and compute recovery | Does not own account/payment/settlement policy or blockchain consensus |
| Team 03 — Platform & Marketplace | Identity/account, service discovery, defined tasks, orders, payment coordination, private delivery, feedback and platform Reputation workflows | Does not own model runtime or blockchain consensus/validator internals |
| Team 04 — Blockchain & Financial Infrastructure | Blockchain core/P2P, transactions, consensus, wallet/asset, Full Nodes, Validators, AI Task Verification and chain-side reward/settlement | Does not own application navigation, compute scheduling or customer-facing order policy |

## Shared-capability rule

A UI component may present a status or action without owning the authoritative state. The domain owner must provide the source of truth and a real contract before the application depends on it. No shared database, event bus, global authorization service, notification service or audit log is assumed.

## Evidence and limits

Source §§1–3, 9–20 and 21–29; Team Registry Blob b76469410497f2204928656c671cfedeedf1a05c; [System Architecture and Deployment](task-reports-system-architecture-and-deployment.md); Design Engineer overall vision; UX/Interaction Engineer overall vision. No product modules, source symbols or deployed services were present in the inspected current-main Tree; this is a logical ownership catalogue only.
