# Overall Vision — Design Engineer

## Purpose
Maintain a coherent, accessible, implementation-ready visual system while preserving approved product intent and documented interface requirements.

## Durable product context
- The authoritative product specification is Production/task-decomposition/main-document.md.
- The initial application platform is Windows and the specified UI language is English.
- The product has user-facing areas for AI Workspace, Explore, Blockchain & Wallet, and Settings. The detailed specification also describes Dashboard and Orders & Deliveries as wider operational views.
- The product includes local model use, creation/joining of distributed networks, defined tasks, service discovery, orders/deliveries, wallet and blockchain-related workflows. Design only what is relevant to an approved task.
- The source contains proposals and open decisions; they remain proposals/open decisions until approved.

## Principles to preserve
1. Keep components, typography, colors, layout hierarchy, and visual states consistent.
2. Design for the documented Windows-first desktop context and supported resizing/scaling.
3. Ensure visual decisions support clarity, accessibility, and predictable operation.
4. Provide implementation-ready specifications, not vague aesthetic opinions.
5. Do not invent screens, features, final branding decisions, or behavior outside approved scope.
6. Keep current implementation separate from proposed design.

## Append-only durable task notes
Append concise task-ID-labelled visual principles, component constraints, approved decisions, and unresolved design questions. Never rewrite prior entries.

## Owner-Directed UI Design Baseline — 2026-11-27
This is the approved design baseline for the application-wide visual language. It operationalizes, but does not replace or rewrite, the read-only product specification in `Production/task-decomposition/main-document.md`, especially Sections 2, 3, 11, 12, 16–19, 21–28 and 32. It applies to every approved product screen, not just the dashboard.

### Five-color rule — the only canonical UI palette

The product UI uses exactly these five canonical colors. Blue is the primary brand and interaction color.

| Token | Exact HEX | RGB | Required use |
|---|---|---|---|
| Primary Blue | `#2563EB` | `37, 99, 235` | Primary actions, selected navigation, links, focus indicators, active controls and key interactive emphasis |
| Deep Navy | `#0F172A` | `15, 23, 42` | Main headings, primary body text, high-emphasis icons and dark text surfaces |
| Slate Gray | `#64748B` | `100, 116, 139` | Secondary text, metadata, subdued icons, outlines and dividers |
| Soft Gray | `#F1F5F9` | `241, 245, 249` | Application canvas, grouped background regions and subtle neutral surfaces |
| White | `#FFFFFF` | `255, 255, 255` | Cards, forms, dialogs, menus and elevated content surfaces |

Rules:
- These five HEX values are the complete canonical palette. Do not introduce a sixth independent hue, arbitrary page-specific color, or unrelated gradient.
- Opacity variants may be derived from one of these five colors for hover, pressed, selected, border or overlay states; they must not introduce another hue.
- Use Primary Blue consistently for the same interaction meaning across the application. Do not use it as decoration where no interaction or hierarchy is intended.
- Use Deep Navy for readable primary text and Slate Gray only where secondary emphasis remains legible.
- Keep body text and controls readable against their actual surfaces. Primary Blue and Deep Navy may be used for text on White/Soft Gray; use White text on Primary Blue for filled primary actions. Do not rely on color alone to communicate state.
- Success, warning, error, pending, disabled and destructive states must also have explicit text, iconography and/or shape treatment. Do not add traffic-light colors outside the five-color palette without a separately approved change to the five-color rule.
- Check contrast for every real text/background pairing during implementation; do not assume that a color is accessible in every pairing merely because it belongs to this palette.

### One application-wide visual system

All pages use the same application shell defined by the product specification:
- Navigation Sidebar for the same global destinations.
- Top Bar for page title, breadcrumbs where useful, internet and blockchain status, wallet balance, notifications, account menu and a Network selector only when multiple networks are active.
- Main Content Area for page-specific content.

Keep shared component appearance consistent: page headers, cards, tables, forms, buttons, input controls, tabs, breadcrumbs, status indicators, alerts, dialogs, empty states, loading states and confirmation surfaces. A component must not acquire a different visual language merely because it belongs to AI Workspace, Explore, Orders & Deliveries or Blockchain & Wallet.

Use a restrained desktop product style: clear hierarchy, generous but efficient spacing, aligned content, readable density and minimal decoration. Use one consistent Windows-friendly sans-serif typography system (Segoe UI/system UI fallback), a 4/8/12/16/24/32 spacing scale, consistent control heights and consistent corner/border treatment. Visual polish must never obscure operational information.

### Responsive layout specification

Responsive behavior is based on the available logical viewport width (effective CSS/device-independent pixels), not the physical monitor resolution or a device-name guess. The same page must reflow when the user resizes, maximizes, restores or snaps the Windows window.

Use these canonical layout ranges:

| Logical viewport width | Layout mode | Required behavior |
|---|---|---|
| `>= 1440 px` | Wide desktop | Expanded 256 px sidebar; flexible multi-column content; up to four summary cards only where each remains readable; wide data views may use available space |
| `1200–1439 px` | Standard desktop | Expanded 256 px sidebar; normally two or three content columns; prevent cards and forms from becoming cramped |
| `1024–1199 px` | Compact desktop | Collapse sidebar to a 72 px icon rail with accessible labels/tooltips; use at most two content columns; simplify noncritical Top Bar items into menus |
| `768–1023 px` | Narrow window | Replace the permanent sidebar/rail with an accessible navigation drawer; use one column by default and two only when each column has sufficient width; wrap or relocate secondary Top Bar items |
| `< 768 px` | Very narrow fallback | Use a single-column content flow and overlay navigation; stack cards and form fields; keep all actions reachable; allow local scrolling for dense tables rather than shrinking text or controls to illegibility |

Additional responsive invariants:
- Treat 800 × 600 logical pixels as the minimum recommended usable window target, not as permission to clip content below that size. Below it, preserve access through scrolling, wrapping and compact navigation; never overlap or silently remove essential controls.
- Support Windows display scaling at 100%, 125%, 150%, 175% and 200%. All dimensions, typography and hit areas must scale with logical units; do not assume physical pixels equal logical pixels.
- Use responsive Grid/Flex layouts and minimum-content constraints. Set shrinkable children to allow shrinking; prevent long IDs, addresses, filenames, model names and transaction hashes from forcing the entire page wider.
- Do not give a page, card, form or dialog a fixed width that prevents it fitting the available content area. Avoid fixed heights for content-bearing regions; allow vertical scrolling.
- The main page must not create accidental horizontal scrolling. When a genuinely wide data table cannot be transformed without losing meaning, confine horizontal scrolling to that table region and keep its key identifier/status columns available.
- At narrow widths, convert dense tables to structured cards or stacked key/value rows when that preserves the information. Never hide financial, security, order or validation facts merely to fit.
- Forms use two columns only when the available width supports clear labels and comfortable controls; otherwise stack fields in one column. Keep primary and destructive actions visible and unambiguous.
- Dialogs and menus must fit within the viewport, use a bounded maximum height, and scroll internally when necessary. They must not open off-screen.
- Charts, network maps and node lists must resize, reflow or provide a local scroll/zoom strategy without hiding their legends or critical status.
- Preserve keyboard focus visibility, readable labels and usable hit targets in every layout mode. Do not solve responsive pressure by reducing text or control sizes below usable limits.

### Responsive design verification matrix

A later implementation must be visually and functionally checked at minimum at:
- 1024 × 768
- 1280 × 720
- 1366 × 768
- 1920 × 1080
- 2560 × 1440
- 3440 × 1440

Repeat representative checks at Windows scaling levels of 100%, 125%, 150% and 200%, including resizing and snapped-window states. Record actual results; this baseline is a specification, not evidence that implementation has already passed.

### Design acceptance rules

A screen is not design-complete unless it:
1. uses the five-color palette and shared component language;
2. fits the relevant responsive modes without clipped or overlapping content;
3. preserves visual hierarchy and readable density;
4. defines default, hover, focus, selected, disabled, loading, empty, success, warning and error appearances where relevant;
5. remains consistent with the source-defined page and workflow; and
6. can be implemented without inventing an unapproved product capability.


## WP-APP-001 — Windows desktop shell, navigation and dashboard baseline — 2026-12-07

**Status and authority.** This is the design/domain baseline produced for WP-APP-001. It refines only the owner-authored product source in `Production/task-decomposition/main-document.md` §§2–3 and the existing design baseline above. It does not approve an application framework, runtime, route-ID syntax, storage policy, wallet/security policy, new feature or backend ownership. English is the required UI language; Windows is the initial target. Current design is specified below; it is not evidence that a Windows application or interactive screen has already been implemented.

### 1. Screen inventory and navigation map

The four primary product areas remain exactly those in the source: **AI Workspace**, **Explore**, **Blockchain & Wallet**, and **Settings**. **Dashboard** and **Orders & Deliveries** are global operational views in the detailed information architecture; they supplement rather than replace the four primary areas.

| Global view / primary area | Source-defined destinations |
|---|---|
| Dashboard | Overview |
| AI Workspace | Run Model Locally; Create a Network; Join an Existing Network; Defined Tasks; Completed Tasks History; Rewards |
| Explore | Discover Services; Categories; Search and Filters |
| Orders & Deliveries | My Orders; Incoming Orders; Deliveries; Disputes |
| Blockchain & Wallet | Overview; Wallet; Send; Receive; Transaction History; Reputation; Reputation Bonds; Validator Center; Task Verification Center; Coin Rules; Blockchain Explorer |
| Settings | Account; Security; Wallet Security; Notifications; Privacy; Storage; Application Preferences |

**Navigation hierarchy.** Present Dashboard and Orders & Deliveries as global operational destinations, and preserve the four source-defined primary product areas as the main feature groups. Keep each listed destination under exactly one parent in the canonical destination registry. Do not silently add an unnamed feature page, move a destination into a competing navigation system, or hide Orders & Deliveries inside Explore. The exact visual order, stable route identifiers, route guards, breadcrumb derivation, history behavior and unavailable-route behavior are assigned to WP-APP-010/WP-APP-011; this baseline fixes the inventory and grouping, not those lower-level contracts.

### 2. Shared application shell

Use one application-wide shell for every destination; page modules supply only the content region and must not create parallel sidebars, top bars or competing navigation.

| Region | Required content and behavior |
|---|---|
| Navigation Sidebar | Global navigation destinations from the inventory above. It can collapse; selected destination and current focus remain discernible. At narrow widths it becomes the approved navigation drawer/overlay instead of consuming the content width. |
| Top Bar | Page Title; Breadcrumb Navigation; Internet Status; Blockchain Synchronization Status; Wallet Balance; Notifications; Account Menu. Show the Network selector only when more than one network is active. Do not display a permanent selector for a single-network or no-network state. |
| Main Content Area | The page heading and page-specific content, composed using shared layout, cards, forms, tables, dialogs, status indicators and common empty/loading/error patterns. It owns vertical page scrolling; wide data tables may scroll inside their own bounded region. |

The Top Bar is global and consistent. A page may expose context-specific actions in its content area, but it must not duplicate or redefine global status indicators. A status that is unknown or unavailable must not be presented as healthy. Wallet and network information must come from an authorized current source; the shell must not synthesize balance, synchronization or connectivity values.

### 3. Shared UI conventions and semantic states

Use only the five already-approved palette tokens: Primary Blue `#2563EB`, Deep Navy `#0F172A`, Slate Gray `#64748B`, Soft Gray `#F1F5F9`, and White `#FFFFFF`. Do not add a sixth hue, an unapproved gradient or page-specific palette. Opacity variants may derive from the five approved colors. Do not use color alone for success, warning, error, pending, disabled or destructive meaning; pair the state with clear text and/or an icon/shape. Actual contrast pairs still require verification.

Use the shared Segoe UI/system UI typography approach and 4/8/12/16/24/32 spacing scale defined in the Design Engineer baseline. Keep headings, page headers, cards, buttons, form controls, tabs, breadcrumbs, tables, dialogs, notifications and status treatments consistent across all page groups. Prefer readable density and clear alignment over decorative variation. Reuse shared components rather than creating page-specific lookalikes.

Define and preserve distinct states where relevant: loading, empty, zero-result, stale, unavailable, success, warning, error, disabled, selected, busy and keyboard focus. A true numeric zero is not the same as missing/unavailable data; a stale value is not current; an empty list is not a failed query. Errors need an actionable, safe recovery message when the owning workflow defines one. Unapproved retry, cancellation or persistence semantics remain with the appropriate child contract.

### 4. Dashboard content and data contract boundary

The Dashboard is an account-level summary, not a second source of truth. Display the source-defined groups and fields:

| Dashboard group | Fields |
|---|---|
| Account Overview | Available Balance; Locked Reputation; Locked Validator Stake; Pending Rewards |
| AI Overview | Active Models; Active Networks; Active Tasks; Network Health |
| Orders Overview | Incoming Orders; Active Orders; Completed Orders; Orders Requiring Attention |
| Recent Activity | Latest Transactions; Latest Rewards; Latest Orders; Latest Network Events |
| Quick Actions | Run Model; Create Network; Join Network; Explore Services; Open Wallet |

For every displayed metric or activity item, the eventual data contract must identify its authoritative producer, unit/format where applicable, observation/freshness information, authorization boundary and unavailable behavior. **Those producer identities, query shapes, refresh intervals and stale thresholds are not decided here**; WP-APP-014 owns the dashboard field dictionary/freshness/query contract, and WP-APP-015 owns action destinations and interaction/error states. Until those contracts exist, do not invent values, counts, balances, network health or recent events, and do not render missing data as zero.

Quick Actions must resolve to the corresponding existing source-defined capability: Run Model → Run Model Locally; Create Network → Create a Network; Join Network → Join an Existing Network; Explore Services → Discover Services; Open Wallet → Wallet. This is a destination mapping, not authorization to implement those capabilities in the dashboard task. Role-specific information must not be shown merely because a role exists in the product; show it only when relevant to the user's activated role and authorization.

### 5. Settings information architecture

Keep the source-defined categories intact and make them discoverable under one Settings area:

1. Account
2. Security
3. Wallet Security
4. Notifications
5. Privacy
6. Storage
7. Application Preferences

This task establishes the category inventory only. It does not invent individual preferences, default values, settings types, local-versus-account-synced persistence, secret storage, synchronization, retention or reset behavior. WP-APP-016 owns typed preference groups and persistence ownership; WP-APP-017 owns edit/save/cancel/reset, validation, conflict, sensitive-change confirmation and failed-persistence behavior. A control must never imply that an edit is saved until the owning persistence operation confirms success.

### 6. Windows resizing, display scaling and accessibility

Apply the existing canonical logical-viewport breakpoints without inventing alternatives:

| Logical width | Shell behavior |
|---|---|
| `>= 1440 px` | Expanded 256 px sidebar; fluid multi-column content where readable |
| `1200–1439 px` | Expanded 256 px sidebar; normally two or three content columns |
| `1024–1199 px` | 72 px icon rail with accessible labels/tooltips; at most two content columns |
| `768–1023 px` | Accessible navigation drawer; one content column by default |
| `< 768 px` | Single-column flow and overlay navigation; stack cards and form fields |

Use logical viewport width and Windows scaling, not physical monitor size or device labels. Respect the approved scaling test points 100%, 125%, 150%, 175% and 200%. The 800 × 600 logical-pixel value is a minimum recommended usable-window target, not a fixed enforced minimum or permission to clip content below it. Use fluid Grid/Flex layouts, allow children to shrink, prevent long IDs/addresses/filenames from widening the whole app, and confine horizontal scrolling to genuinely wide tables. Keep essential financial, security, order and validation information reachable. Dialogs and menus must remain viewport-bounded and scroll safely.

Keyboard access is a required acceptance dimension, not an optional polish item: navigation and critical actions must be operable without pointer-only interaction; focus must remain visible; opening/closing a dialog must not strand focus. Exact tab order, escape handling, modal focus trap/restore and control-specific keyboard rules are delegated to WP-APP-018. Contrast, text hierarchy, clipping and high-DPI pass/fail rules are delegated to WP-APP-019. The accepted viewport verification set remains 1024×768, 1280×720, 1366×768, 1920×1080, 2560×1440 and 3440×1440, with representative scaling checks at 100%, 125%, 150% and 200%. These are future implementation acceptance conditions, not claims of a runtime test already passed.

### 7. Explicit ownership and downstream hand-off

| Work package | Downstream responsibility |
|---|---|
| WP-APP-002 | Window lifecycle, shell-region constraints, resize/reflow behavior; implementation remains separately gated |
| WP-APP-003 | Canonical destination registry, route identity, authorization, breadcrumbs and navigation history |
| WP-APP-004 | Reusable component contracts, interaction APIs and semantic state catalogue |
| WP-APP-005 | Dashboard authoritative data sources, freshness/query contract and action/error behavior |
| WP-APP-006 | Settings preference schema, persistence classification and save/reset interactions |
| WP-APP-007 | Keyboard/focus specification, contrast/typography/high-DPI matrix and later integrated acceptance |

No work package above is claimed complete by this parent baseline. The parent establishes the source-aligned inventory and shared acceptance boundary; each child retains ownership of its detailed output and verification. WP-APP-020 remains the only task allowed to bootstrap the actual Windows product target, and only after the owner-approved WP-ARCH-020 decision. Do not create application source roots, choose a UI framework or claim a build/runtime result in WP-APP-001.

### 8. Open decisions deliberately preserved

The following remain unresolved and are not silently decided by this UI baseline: Windows UI framework and runtime; product target/source roots; exact stable route-ID convention; exact minimum window dimensions; dashboard data producers, units where unspecified, refresh intervals and stale thresholds; settings preference types/defaults and local-versus-account-synced ownership; wallet/secret handling; exact error/retry/cancel behavior in domain workflows. Resolve each only in its owning approved task or explicit owner decision.

### 9. WP-APP-001 acceptance mapping

- The six global/primary groups and all source-defined destinations above cover the complete Section 3 inventory.
- Windows-first and English UI constraints are explicit and testable.
- The one-shell/three-region structure and conditional Network selector are specified.
- Dashboard metrics, activity and actions are enumerated, with data-source and freshness ownership explicitly assigned downstream instead of fabricated.
- All seven Settings categories are present; preference and persistence decisions remain with their designated child tasks.
- Shared visual states, keyboard/focus requirements, breakpoints, Windows scaling and responsive verification sizes are documented and traceable to the approved Design Engineer baseline.
- Implementation, Windows build, runtime and integration acceptance are explicitly not claimed by this specification task.
