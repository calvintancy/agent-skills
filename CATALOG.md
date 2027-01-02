# Skill catalog

Each entry opens the instructions for one skill. Keep its scripts and references together when installing. See the [upstream directory](UPSTREAM.md) for external packages.

## Swarm workflows (6)

- [app-swarm](skills/app-swarm/SKILL.md) — Compare working app variants, stress-test user journeys and replay failures across interruptions, devices and input methods. Use for app workflow hardening. Skip general critiques, game testing and routine bug fixes.
- [design-swarm](skills/design-swarm/SKILL.md) — Explore deliberately different visual or interaction designs with working prototypes in a local switcher. Use for creative alternatives before choosing a direction. Skip routine styling, workflow hardening and game balance.
- [game-swarm](skills/game-swarm/SKILL.md) — Compare playable game variants, stress mechanics with seeded bots, test balance and verify frame budgets. Use for game playtesting and hardening. Skip general app tuning and ordinary debugging.
- [mutation-swarm](skills/mutation-swarm/SKILL.md) — Test whether a passing suite detects plausible defects by making isolated single changes, replaying survivors and strengthening assertions. Use for mutation testing and test adequacy audits.
- [research-swarm](skills/research-swarm/SKILL.md) — Independently reproduce an empirical estimate, trace discrepancies and test sensitivity to defensible research choices. Use for empirical replication and robustness across specifications. Skip general literature searches and ordinary code review.
- [review-swarm](skills/review-swarm/SKILL.md) — Review a product, feature, system or workflow from multiple perspectives. Use for a critique of real use, failure modes and simpler alternatives. Skip routine diff review and single-bug debugging.

## Agent workflows and evaluation (16)

- [background-agent-instant-death-relaunch](skills/background-agent-instant-death-relaunch/SKILL.md) — Use when a background worker exits immediately with no substantive result and the assignment appears never to have started.
- [claude-code-skill-update-audit](skills/claude-code-skill-update-audit/SKILL.md) — Use when reviewing Claude Code skill updates, missing descriptions, duplicate plugin scopes or unexpected configuration precedence.
- [code-100x](skills/code-100x/SKILL.md) — Target a 100× speedup, cut code by half, turn past bug fixes into property tests, or prove or refute implicit invariants. Skip routine edits and ordinary debugging.
- [codex-exec-web-search-research](skills/codex-exec-web-search-research/SKILL.md) — Use for authorized web research through Codex exec or when checking whether search is available in a particular CLI environment.
- [codex-model-capacity-retry](skills/codex-model-capacity-retry/SKILL.md) — Use when an agent reports 'Selected model is at capacity', an explicit model-capacity/admission error, or a capacity interruption after writing partial outputs. Safely retry or queue the same bounded task without corrupting evidence, oversubscribing lanes, crossing a usage floor, or misclassifying infrastructure trouble as a task failure.
- [codex-profile-audit](skills/codex-profile-audit/SKILL.md) — Review Codex profile policy, installed skills, plugin hooks and model routing against a user-approved baseline.
- [codex-weekly-limit-guard](skills/codex-weekly-limit-guard/SKILL.md) — Check the local Codex weekly allowance when the user requests a quota reserve for a long-running task.
- [nested-subagent-message-routing](skills/nested-subagent-message-routing/SKILL.md) — Use when a worker report reaches the wrong coordinator or a dependent task is waiting for an internal handoff.
- [openclaw-chatgpt-account-switch](skills/openclaw-chatgpt-account-switch/SKILL.md) — Use when an authorized account change in OpenClaw appears saved but a running service or existing session still uses the previous selection.
- [openclaw-safe-update](skills/openclaw-safe-update/SKILL.md) — Use when reviewing or applying an authorized OpenClaw upgrade involving a gateway, plugins or an external runtime.
- [parallel-reviewers-private-copies](skills/parallel-reviewers-private-copies/SKILL.md) — Use when authorized reviewers need separate writable workspaces and a shared limit on expensive local computations.
- [pipeline-handoff](skills/pipeline-handoff/SKILL.md) — Use on explicit request to make a multistep analysis reproducible, verify its outputs and prepare a concise handoff.
- [poteto-prompt](skills/poteto-prompt/SKILL.md) — Use when asked for Poteto Prompt or to combine multiple skills for one task. Choose and run the relevant app, design, game, mutation, research and review swarms, Code 100x (codex100) and Do the Hard Thing.
- [pstack-external-runner-gotchas](skills/pstack-external-runner-gotchas/SKILL.md) — Use when an Open Pstack runner fails to start, a requested model is unavailable or a required check cannot run in its environment.
- [pua-focus](skills/pua-focus/SKILL.md) — Focused troubleshooting coaching when explicitly requested as pua-focus or PUA mode.
- [skill-lab](skills/skill-lab/SKILL.md) — Measure whether an agent skill or instruction improves outcomes using matched tasks, isolated runs and blinded scoring. Use for skill evaluations and comparisons. Skip ordinary skill authoring and profile checks.

## Empirical research and replication (20)

- [aea-referee](skills/aea-referee/SKILL.md) — Review an empirical economics manuscript, research design or revision. Evaluate identification, measurement, inference, reproducibility and whether the evidence supports the claims.
- [audit-the-claim-layer](skills/audit-the-claim-layer/SKILL.md) — Audit statements in reports, documentation or research summaries against their underlying evidence. Use when a conclusion may exceed the scope of a check or reuse stale results.
- [econ-verify](skills/econ-verify/SKILL.md) — Check empirical Python pipelines for silent failures in panel construction, estimation, resampling and output comparisons. Includes a static checker, runtime checks, simulated examples and regression tests.
- [event-date-dataset-evidence-grading](skills/event-date-dataset-evidence-grading/SKILL.md) — Build or review a dataset of dated events when sources disagree, milestones have several meanings or dates are known only within intervals.
- [exhausting-paper-replication-routes](skills/exhausting-paper-replication-routes/SKILL.md) — Assess whether a paper replication is complete, diagnose failed execution paths and distinguish verification of saved results from independent or original-source reproduction.
- [matlab-to-numpy-replication-port-traps](skills/matlab-to-numpy-replication-port-traps/SKILL.md) — Port a numerical workflow from MATLAB to NumPy or SciPy and isolate discrepancies in file loading, array semantics, linear algebra, solvers or random draws.
- [numpy-accelerate-errstate-spurious-fpe](skills/numpy-accelerate-errstate-spurious-fpe/SKILL.md) — Diagnose unexpected NumPy floating-point warnings or exceptions during matrix operations on Apple Accelerate. Compare numerical results and alternate execution paths before changing error handling.
- [octave-as-matlab-substitute-traps](skills/octave-as-matlab-substitute-traps/SKILL.md) — Evaluate whether GNU Octave can run a MATLAB workflow faithfully. Use when parsing, class behavior, numeric options or file interchange could alter a replication.
- [panel-pipeline-parity](skills/panel-pipeline-parity/SKILL.md) — Audit pandas and Polars panel joins, lags, grouping and partitioned execution for semantic parity during migration or scaling.
- [printed-value-object-enumeration](skills/printed-value-object-enumeration/SKILL.md) — Reconcile a reported value with source data, saved objects or code when several documented definitions or versions might explain a mismatch.
- [prove-pipeline-rebuild-byte-identical](skills/prove-pipeline-rebuild-byte-identical/SKILL.md) — Verify whether a pipeline rebuilds the complete output set byte for byte. Use to isolate hidden inputs, stale artifacts, nondeterministic serialization and genuine value changes.
- [pyfixest-wald-inference](skills/pyfixest-wald-inference/SKILL.md) — Specify and verify Wald tests in PyFixest. Use for linear contrasts, interactions, custom covariance matrices, rank failures or disagreements about reference distributions.
- [regression-explorer](skills/regression-explorer/SKILL.md) — Build an offline interactive coefficient chart from regression results. Use for side-by-side comparisons of predictors, outcomes, standard errors, samples or time windows, especially requests for all X, Y and SE combinations, confidence intervals or robustness across specifications.
- [rehearse-one-time-real-run](skills/rehearse-one-time-real-run/SKILL.md) — Rehearse a restricted or one-time analysis before accessing held-out outcomes. Validate the frozen workflow, failure handling, restart behavior, independent checks and correction process.
- [replication-package-ships-its-own-outputs](skills/replication-package-ships-its-own-outputs/SKILL.md) — Inspect a replication archive for stored intermediates and results. Use them to verify transcriptions, test a port and distinguish saved-output agreement from fresh computation.
- [replication-route-finalization](skills/replication-route-finalization/SKILL.md) — Verify a completed replication workflow before integrating it into a shared analysis. Check reruns, dependencies, target coverage, clean execution and evidence consistency.
- [rounding-envelope-benchmark-tolerances](skills/rounding-envelope-benchmark-tolerances/SKILL.md) — Assess benchmark discrepancies caused by fixed-precision published inputs. Use when failures cluster around small denominators or sums of rounded cells, while preserving the original validation gate.
- [spatial-feature-audit](skills/spatial-feature-audit/SKILL.md) — Audit a distance, proximity or coverage variable derived from spatial data. Use when geocoding, point matching, historical availability or coordinate systems could change an analysis.
- [stata-batch-replication-gotchas](skills/stata-batch-replication-gotchas/SKILL.md) — Diagnose headless Stata execution failures and compare batch estimation with another implementation. Use for missing dependencies, Mata parsing, matrix limits or misleading process status.
- [superseded-data-product-compatibility](skills/superseded-data-product-compatibility/SKILL.md) — Determine whether a successor dataset, API or release satisfies the exact fields, keys and definitions used by an existing pipeline.

## Maps and spatial data (11)

- [address-geocoding-quality](skills/address-geocoding-quality/SKILL.md) — Resolve incomplete or conflicting addresses with approved reference data and report location precision, uncertainty and unmatched records.
- [augment-osm-pbf-with-external-lines](skills/augment-osm-pbf-with-external-lines/SKILL.md) — Insert external line features into a local OpenStreetMap PBF extract with pyosmium. Preserve object order, node references and the intended meaning of closed ways.
- [graph-component-bridging-candidates](skills/graph-component-bridging-candidates/SKILL.md) — Find low-cost paths between disconnected graph components and rank additions by marginal benefit. Use when nearest-source searches miss alternatives or candidate rankings change after each addition.
- [leaflet-boundary-mask](skills/leaflet-boundary-mask/SKILL.md) — Dim areas outside a polygon in Leaflet. Handle interior holes, disconnected shapes, map bounds and interactions across view changes.
- [leaflet-react-strictmode-vanishing-layers](skills/leaflet-react-strictmode-vanishing-layers/SKILL.md) — Diagnose missing Leaflet layers after React development remounts. Check map ownership, effect cleanup, stale references and late asynchronous updates.
- [maplibre-single-file-offline-html](skills/maplibre-single-file-offline-html/SKILL.md) — Build a self-contained MapLibre GL JS page that opens offline. Package styles, workers, glyphs and data, then verify rendering with an empty cache.
- [merge-network-graphs](skills/merge-network-graphs/SKILL.md) — Combine graphs from different sources while preserving connectivity, edge semantics and shortest-path behavior. Diagnose regressions caused by joins, duplicate edges and rounding.
- [networkx-to-scipy-csr-migration](skills/networkx-to-scipy-csr-migration/SKILL.md) — Move weighted shortest-path calculations from NetworkX to SciPy sparse matrices and verify results, memory use and latency. Handle direction, parallel edges and dynamic endpoints.
- [overpass-api-silent-failures](skills/overpass-api-silent-failures/SKILL.md) — Validate OpenStreetMap Overpass JSON responses before caching or interpreting them. Identify incomplete results, misleading empty arrays and outdated snapshots.
- [routing-endpoint-validation](skills/routing-endpoint-validation/SKILL.md) — Validate how routing endpoints attach to a network. Diagnose missing destinations, implausible distances, invalid connections and ambiguous nearest-target results.
- [verify-place-records](skills/verify-place-records/SKILL.md) — Review place records against independent sources. Check identity, location and time separately when listings, map markers or public imagery disagree.

## Documents, sources and public data (16)

- [analyze-youtube-channel-without-video-access](skills/analyze-youtube-channel-without-video-access/SKILL.md) — Use when assessing a YouTube channel with only public metadata, descriptions or authorized transcripts available.
- [anthropic-docs-verbatim-markdown-fetch](skills/anthropic-docs-verbatim-markdown-fetch/SKILL.md) — Use when a Claude documentation page appears truncated or summarized and you need to verify a setting, flag or exact term.
- [bulk-indicator-crosswalks](skills/bulk-indicator-crosswalks/SKILL.md) — Use when matching series across statistical catalogs, changing code lists or different release vintages.
- [chart-digitisation-occlusion-pitfalls](skills/chart-digitisation-occlusion-pitfalls/SKILL.md) — Use when reading values from plotted marks that overlap other series, annotations, legends or clipping boundaries.
- [csv-data-package-correction-release](skills/csv-data-package-correction-release/SKILL.md) — Use when a published tabular dataset needs a corrected release with reproducible differences and consistent metadata.
- [evidence-based-interpretation](skills/evidence-based-interpretation/SKILL.md) — Use when explaining a chart, table or observation and the audience needs to distinguish what was measured from possible interpretations.
- [open-access-paper-version-hunt](skills/open-access-paper-version-hunt/SKILL.md) — Use when a citation is incomplete, an article has several revisions or the publisher page does not provide the full text.
- [open-data-file-download](skills/open-data-file-download/SKILL.md) — Use when a public data portal prepares exports asynchronously or returns a temporary download link.
- [pdf-specialist](skills/pdf-specialist/SKILL.md) — Use for difficult PDF extraction involving equations, tables, footnotes, mixed scans or multi-column reading order.
- [pdf-table-numeral-corruption](skills/pdf-table-numeral-corruption/SKILL.md) — Use when an extracted number could have a missing decimal, a substituted sign, an incorrect exponent or the wrong column.
- [pdf-table-overprinted-rows](skills/pdf-table-overprinted-rows/SKILL.md) — Use when PDF table extraction merges nearby lines, interleaves cell text or drops records that still exist in the text layer.
- [public-aggregate-coverage](skills/public-aggregate-coverage/SKILL.md) — Use when a public composite indicator includes a restricted input and you need to establish which series are actually available.
- [pxweb-api-ingestion-pitfalls](skills/pxweb-api-ingestion-pitfalls/SKILL.md) — Use when querying a PxWeb endpoint, decoding JSON-stat observations or debugging empty or misaligned multidimensional tables.
- [sdmx-bulk-data](skills/sdmx-bulk-data/SKILL.md) — Use when downloading multidimensional statistics from an SDMX service or reconciling an API result with a bulk archive.
- [statistical-table-json-api](skills/statistical-table-json-api/SKILL.md) — Use when a statistical portal renders tables in a browser and its public API supplies nested rows, periods and metadata.
- [wayback-author-source-recovery](skills/wayback-author-source-recovery/SKILL.md) — Use when a public citation or author page is missing and a dated web archive may preserve the source or its original link.

## Backtesting and market data (4)

- [backtest-execution-resolution](skills/backtest-execution-resolution/SKILL.md) — Assess historical order fills when signals and executions use different time resolutions, or when a price bar allows several possible event sequences.
- [backtest-outcome-decomposition](skills/backtest-outcome-decomposition/SKILL.md) — Explain why a historical simulation’s success rate and average payoff diverge. Use to separate sample changes, outcome rules, cost assumptions and uncertainty.
- [backtest-timestamp-alignment](skills/backtest-timestamp-alignment/SKILL.md) — Align event, availability, decision and execution timestamps in historical simulations. Use to diagnose look-ahead, timezone errors or ambiguous interval labels.
- [validate-new-market-data-source](skills/validate-new-market-data-source/SKILL.md) — Evaluate a market data feed before using it in research or historical simulations. Check field semantics, coverage, identity, time alignment and consistency against an independent source.

## macOS and Swift (15)

- [apple-silicon-cpu-time-mach-ticks](skills/apple-silicon-cpu-time-mach-ticks/SKILL.md) — Diagnose implausible CPU time or CPU percentages on macOS, especially when sampling Mach time counters on Apple silicon.
- [macos-app-release](skills/macos-app-release/SKILL.md) — Prepare, validate, publish or install a macOS app release. Use when checking version metadata, build provenance, signing or package integrity.
- [macos-app-store-sandbox-api-probe](skills/macos-app-store-sandbox-api-probe/SKILL.md) — Test whether a macOS API works under App Sandbox by comparing disposable signed builds, including failures that occur before startup.
- [macos-ax-enhanced-ui-window-moves](skills/macos-ax-enhanced-ui-window-moves/SKILL.md) — Diagnose delayed or intermediate window frames after macOS Accessibility writes. Use when a move appears to animate, stall or fail intermittently.
- [macos-ax-window-snap-jumps-back](skills/macos-ax-window-snap-jumps-back/SKILL.md) — Diagnose macOS Accessibility window changes that reverse, miss their target or report success before the frame settles. Includes focused-window and write-order probes.
- [macos-global-hotkey-conflict-audit](skills/macos-global-hotkey-conflict-audit/SKILL.md) — Investigate macOS global shortcut conflicts using system settings, temporary Carbon registration and Accessibility menu inspection.
- [macos-launch-agent-blocked-after-app-replace](skills/macos-launch-agent-blocked-after-app-replace/SKILL.md) — Diagnose a macOS LaunchAgent that stops starting after an app update, including OS_REASON_CODESIGNING, spawn failures and stale code requirements.
- [macos-menubar-app-misses-accessibility-grant](skills/macos-menubar-app-misses-accessibility-grant/SKILL.md) — Diagnose a macOS menu bar or LSUIElement app that continues to report missing Accessibility trust after the user changes permission.
- [macos-menubar-popover-fit-short-screens](skills/macos-menubar-popover-fit-short-screens/SKILL.md) — Size a macOS NSPopover for a status item on short or scaled displays. Use when content clips, the popover shifts sideways or controls fall off screen.
- [macos-stale-python-server](skills/macos-stale-python-server/SKILL.md) — Investigate stale responses from a local Python development server on macOS after a restart. Check listening sockets, reloaders, port conflicts and caches.
- [macos-swiftui-popover-updates-while-closed](skills/macos-swiftui-popover-updates-while-closed/SKILL.md) — Investigate hidden SwiftUI layout, subscriptions or CPU use after an NSPopover closes. Use when idle work increases after a view has been shown.
- [macos-tesseract-sandbox-tmp-read](skills/macos-tesseract-sandbox-tmp-read/SKILL.md) — Diagnose Tesseract or Leptonica read failures on macOS when an image exists in a temporary directory but the OCR process cannot open it.
- [macos-tmp-cleaner-scratch-loss](skills/macos-tmp-cleaner-scratch-loss/SKILL.md) — Diagnose missing files in a macOS temporary directory and plan recovery. Use when an existing scratch directory is unexpectedly empty or incomplete.
- [swift-test-without-xcode](skills/swift-test-without-xcode/SKILL.md) — Run Swift package checks with macOS Command Line Tools when SwiftPM cannot import Testing or XCTest. Includes a limited synchronous XCTest stand-in.
- [swiftui-progressview-macos-tint-ignored](skills/swiftui-progressview-macos-tint-ignored/SKILL.md) — Diagnose an ignored tint on a macOS SwiftUI linear ProgressView and build an accessible determinate bar when custom rendering is needed.

## Engineering and delivery (20)

- [brand-rename-sweep-blind-spots](skills/brand-rename-sweep-blind-spots/SKILL.md) — Use when renaming a product across code, configuration, generated assets and public-facing text.
- [do-the-hard-thing](skills/do-the-hard-thing/SKILL.md) — Fix recurring bugs and performance bottlenecks at the source. Use when a workaround hides a failure, code slows at scale, a hot path needs optimization, or frames miss budget. Compute hardware limits and keep only measured gains. Keep cold bug fixes simple.
- [git-noninteractive-partial-staging](skills/git-noninteractive-partial-staging/SKILL.md) — Stage only some hunks of a file without git add -p (agent shells, CI, no TTY). Use when one file mixes changes for two commits, or interactive git flags are refused. Filters git diff -U0 into git apply --cached --unidiff-zero.
- [git-worktree-suite-red-missing-ignored-data](skills/git-worktree-suite-red-missing-ignored-data/SKILL.md) — Diagnose a test suite that fails in bulk inside a git worktree but passes in the main checkout. Use for many fixture or setup errors (FileNotFoundError on data/, KeyError on a path variable): git-ignored files don't exist in a worktree.
- [github-analysis-report-delivery](skills/github-analysis-report-delivery/SKILL.md) — Use when packaging a report for a GitHub release or fixing reader links between documentation, archives and rendered HTML.
- [github-first-push-large-file-audit](skills/github-first-push-large-file-audit/SKILL.md) — Use before a first GitHub push or when the remote reports an oversized file absent from the current working tree.
- [hidden-attribute-css-display-override](skills/hidden-attribute-css-display-override/SKILL.md) — Use when setting the HTML hidden attribute leaves a component visible because its CSS still sets display.
- [iana-tzdata-pre-standardization-lmt](skills/iana-tzdata-pre-standardization-lmt/SKILL.md) — Use when an IANA time zone yields a surprising offset with minutes or seconds for a historical timestamp.
- [mobile-horizontal-overflow-culprit](skills/mobile-horizontal-overflow-culprit/SKILL.md) — Use when a page scrolls sideways on a narrow screen or the document is wider than the viewport.
- [offline-seed-data-shadows-live-capture](skills/offline-seed-data-shadows-live-capture/SKILL.md) — Use when an import succeeds but the output unexpectedly contains fallback, demo or stale cached data.
- [orphaned-worktree-commits](skills/orphaned-worktree-commits/SKILL.md) — Use when a local Git commit disappeared after a branch or worktree was removed and may still exist in the object database.
- [pandas-3-str-dtype-scan-false-negative](skills/pandas-3-str-dtype-scan-false-negative/SKILL.md) — Use when a pandas 3 text scan silently skips strings or a conversion truncates labels and merges distinct groups.
- [playwright-evaluate-chainable-return-hang](skills/playwright-evaluate-chainable-return-hang/SKILL.md) — Use when a browser-side action runs but page.evaluate never resolves or returns an unexpected object.
- [publish-multipage-site-as-claude-artifacts](skills/publish-multipage-site-as-claude-artifacts/SKILL.md) — Use when asked to publish linked HTML pages as Claude artifacts and the host supports creating and updating them.
- [python-dual-import-root-duplicate-classes](skills/python-dual-import-root-duplicate-classes/SKILL.md) — Use when two classes appear identical but isinstance, registration, exception handling or identity checks disagree.
- [python-server-memory-profiling](skills/python-server-memory-profiling/SKILL.md) — Use when investigating high baseline memory, startup peaks, growth across requests or out-of-memory failures.
- [rdap-domain-availability-checks](skills/rdap-domain-availability-checks/SKILL.md) — Use when screening candidate domains through public RDAP registration records or investigating ambiguous availability results.
- [strict-process-monitor-false-kills-macos](skills/strict-process-monitor-false-kills-macos/SKILL.md) — Use when a supervised job stops unexpectedly and the monitor reports a sampling timeout, missing process or resource limit.
- [tracked-code-imports-untracked-file](skills/tracked-code-imports-untracked-file/SKILL.md) — Use when code runs locally but depends on untracked helpers, ignored inputs or generated files absent from version control.
- [webgl-game-headless-playtest](skills/webgl-game-headless-playtest/SKILL.md) — Use to automate a browser game's input and state checks, diagnose stalls and measure rendering under repeatable conditions.
