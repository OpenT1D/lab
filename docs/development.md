# Development guide

The root toolchain checks the research software and builds the repository documentation. It also runs the two standard-library synthetic MMTT tasks; it does not install OpenT1D as a simulation package. No physiological models or clinical datasets are downloaded by the root setup commands.

Read the [README](../README.md), [contribution guide](../CONTRIBUTING.md) and applicable [roadmap item](../ROADMAP.md#now-next-and-later) before substantial work. The roadmap owns implementation order; this guide owns development navigation and verification practice. Task guides own runnable research procedures and their evidence boundaries.

## Set up

Install Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). From your clone, run:

```sh
uv sync --locked
```

The repository selects Python 3.12 through `.python-version`. uv creates an isolated `.venv` and installs the versions in `uv.lock`; it can download Python if the selected version is unavailable. The first setup needs network access. See [uv's Python guidance](https://docs.astral.sh/uv/guides/install-python/) if your environment manages Python separately.

`pyproject.toml` currently contains a development dependency group only. There is no published simulation package. Select an environment from the task, rather than adding native dependencies to root tooling:

| Work | Environment and canonical procedure |
| --- | --- |
| Documentation, root contracts, orchestration and both synthetic MMTT tasks | Root `.venv`, `.python-version`, `pyproject.toml` and `uv.lock`; [paired analysis](observation-analysis.md) and [sampling](mmtt-sampling.md) need no physiological simulator or R. |
| Controlled frontend checks | Root tests invoke the installed `node` executable for `tests/gui_*.mjs` and the usability fixture. These are controlled DOM checks, not a real-browser suite. Some tests skip if Node is absent; record that skip rather than claiming frontend coverage. |
| M0/M1/P1 native physiology | Separate `experiments/m0/simglucose` project and lock; follow [M1](m1-tutorial.md) or [P1](p1-external-controller.md). |
| M2 cross-engine work | Separate simglucose project plus `experiments/m0/lt1/package-lock.json`; follow [M2](m2-tutorial.md), including its Node requirements. |
| M3 statistical estimator | Separate `experiments/m3/runtime` project and lock; follow [M3](m3-tutorial.md). Researcher-supplied predictors retain their own declared runtime contract. |
| M4 native studies | The selected task uses the simglucose, `experiments/m0/simglucose_secure` or `experiments/m4/beta_cell/runtime` project. Use its canonical guide, including the [maintained study](m4-maintained-study.md), and [task setup](task-setup.md) to inspect the explicit selection. |
| Packaged application | The [Windows candidate](windows-installation.md) has its own admitted runtime and build procedure. Its checks do not verify a new Mac package. |

The [public installation policy](publication-security.md) excludes historical native installation from the initial maintained public source scope. Native tutorial commands remain research records; an environment directory or an old `secure` name does not establish current public support. Task setup planning/checking is passive; installation is a separate operation subject to that policy. Do not install every runtime merely to edit root tooling or documentation.

## Component and test map

Ownership below means the implementation boundary responsible for a behavior. Review assignment remains with the maintainer in `.github/CODEOWNERS`; this table does not assign people or announce a stable general API. These are representative existing checks, not a coverage guarantee. Inspect the named test and its fixtures before selecting it, then include callers and readers affected by the change.

| Component boundary | Implementation to inspect | Existing checks and their bounded purpose |
| --- | --- | --- |
| Repository tooling and documentation | `scripts/check.py`, `docs/conf.py`, `docs/_toc.yml` | `tests/test_repository.py`: navigation, build failure, publication exclusions and rendered language. `tests/browser/documentation*.spec.mjs`: rendered-page assets, browser errors, search/theme behavior and fault probes. Markdown/YAML/style checks run separately in `scripts/check.py`. |
| Task registry, dispatch and setup | `experiments/workflows/`, `experiments/setup/` | `test_workflow_entry.py`, `test_workflow_study.py`, `test_task_setup.py`: passive checks, explicit runtime selection, dispatch, source binding and installation refusal. Test files in this table are under `tests/` unless stated otherwise. |
| OT-059 shared contract packet | `experiments/shared_contracts/`; [contract guide](shared-core-contracts.md) | `test_shared_contract_packet.py`: ten-route inventory, two-route metadata/lineage, refusal, actual MMTT and controlled M4 failed-launch/relocation readers. No native M4 success or route migration. |
| Minimal OT-061/064 project services | `experiments/shared_services/`; [service guide](shared-project-services.md) | `test_shared_services.py`: complete event ledger, freezes/retries, isolated MMTT workers, controlled M4 failure, forensic recovery, native readers/relocation and observed nested POSIX ownership. No installed SDK or native M4 success. |
| OT-062 LT1 worker successor | `experiments/lt1_diagnostic/`; [worker guide](research/ot062-lt1-native-worker.md) | `test_lt1_native_loader.py`: invented admission/constructor controls and production refusal. No native setup/import, positive ts-node registration or host execution qualification. |
| OT-062 simglucose audit-1 fixtures | `experiments/simglucose_audit/`; [consumer/bootstrap guide](research/ot062-simglucose-audit1-fixtures.md) | `test_simglucose_audit.py`, `test_simglucose_runtime_sources.py`, `test_simglucose_worker_fixture.py`, `test_simglucose_worker_journal.py`, `test_simglucose_compat_fixture.py`, `test_simglucose_intake_collector.py`, `test_simglucose_host_qualification_fixture.py` and `test_adapter_audit.py`: fixed invented-engine consumer, independent arithmetic/actions/consumption/failure-prefix reconstruction, passive metadata checks and fixed owned Python IPC/stop/backpressure/finish-block controls, durable raw-frame/prefix readback, three fixed invented resource buffers and a bounded passive collector tested only with invented HTTP/body fixtures. The host proposal adds exact role-path argv/environment, twelve matched control specifications and a cold invented-frame reader; no actual OS policy or probe entrypoint is implemented. Host/denial states remain invented; native entry refuses. No selected dependencies, native setup or acceptance. |
| OT-062 opaque runtime intake preparation | `experiments/simglucose_audit/pbs_intake.py`, `pbs_archive.py`; [same canonical guide](research/ot062-simglucose-audit1-fixtures.md#review-candidate-opaque-runtime-intake-preparation) | `test_simglucose_pbs_intake.py`, `test_simglucose_pbs_archive.py`: invented HTTP/framing/redirect/partial-write fixtures, controlled root-Python owned deadlines and cleanup, external approval/origin/source bindings, single-attempt storage, strict invented gzip/ustar grammar and cold report reconstruction. No actual download, runtime archive read, authentication, extraction or member admission; ordinary entries refuse. |
| OT-062 conditional phase-B preparation | `experiments/simglucose_audit/pbs_auth.py`, `pbs_inspection.py`; [phase-B boundary](research/ot062-simglucose-audit1-fixtures.md#review-candidate-conditional-phase-b-authentication-and-inspection) | `test_simglucose_pbs_auth.py`, `test_simglucose_pbs_inspection.py`: fixed invented authentication controls, cold metadata reconstruction, two reads through one owned invented file descriptor, source/name/token/expiry drift and partial-prefix checks. Actual crypto verification, original-archive reads and production inspection remain closed; fixture booleans never supply trust. |
| OT-062 verifier preparation and full-ceiling reader | `experiments/simglucose_audit/verifier_preparation.py`, `pbs_production_inspection.py`; [preparation boundary](research/ot062-simglucose-audit1-fixtures.md#review-candidate-verifier-source-discovery-and-full-ceiling-reader) | `test_simglucose_verifier_preparation.py`, `test_simglucose_pbs_production_inspection.py`: invented transport, bounded single readback, one-shot/cold metadata controls, streaming full-limit generated cases and owned process failure. No network, real archive reads, verifier/native execution, install or build; real admission stays closed. A later private metadata-only assessment binds completed discovery receipts, limited reliance, truncated dependency labels and remaining authentication/read-budget decisions without reopening payloads or changing implementation. |
| OT-062 retained module/notice review | `experiments/simglucose_audit/retained_source_review.py`; [bounded retained-source boundary](research/ot062-simglucose-audit1-fixtures.md#bounded-retained-source-and-notice-review-candidate) | `test_simglucose_retained_source_review.py`: invented source/report fixtures, full bounded lexical labels, literal notice fidelity, exact once-only material passes, source/name/descriptor/window drift and owned blocking-I/O cleanup. A later separately authorized source/report review completed; its source and private-view allowances are consumed. Current follow-up uses existing receipts and derived observations without reopening either body. New material access requires new exact approval. |
| OT-062 selected-tool startup/help preparation | `experiments/simglucose_audit/gh_verifier_probe.py`; [startup/help boundary](research/ot062-simglucose-audit1-fixtures.md#bounded-selected-tool-startup-and-help-candidate) | `test_simglucose_gh_verifier_probe.py`: internally minted invented candidate/stand-in controls, one-pass identity, external consent/source/profile bindings, bounded output and owned process/storage deadlines. Separate private matched OS controls qualify the generated deny-default mechanism on this host using trusted root Python and invented targets. A later approved startup attempt stopped at the version command; actual compatibility remains unqualified. Cryptography, trust-root admission and native execution remain untested and closed. |
| OT-062 selected-tool error review preparation | `experiments/simglucose_audit/gh_error_review.py`; [bounded error review](research/ot062-simglucose-audit1-fixtures.md#bounded-selected-tool-error-review-candidate) | `test_simglucose_gh_error_review.py`: invented report/byte fixtures, exact container and selected-stream bindings, one-shot private view, strict escaped-byte reconstruction and owned I/O/finalization failure. The preceding real startup attempt stopped at the version command; this preparation does not reopen its raw error or run GH. New material access and private delivery require a separate exact decision; all existing gates and native postponement remain. |
| OT-062 narrow system-query successor | `experiments/simglucose_audit/gh_verifier_probe.py`; [query boundary](research/ot062-simglucose-audit1-fixtures.md#narrow-system-query-successor-candidate) | `test_simglucose_gh_verifier_probe.py`: exact singleton system-query policy/source/profile binding, deny-default legacy control and owned-launch failure cases. Separate private controls use trusted root Python and safe host metadata to compare numeric/name page-size access with meaningful neighbor denials. No new GH, asset/error payload read or native model execution; actual GH sufficiency remains unproven. |
| OT-062 host fixture qualification | `experiments/lt1_diagnostic/host_probe.py`; [host record](research/ot062-lt1-host-qualification.md) | `test_lt1_host_probe.py`: pure evidence/source/profile controls. Explicit Darwin arm64 probe uses scripted Python only; native host/runtime/store qualification remains open. |
| OT-062 durable LT1 attempt integration | `experiments/lt1_diagnostic/`; [integration record](research/ot062-lt1-auth-integration.md) | `test_lt1_journal.py`: dual-grant controls, scripted process deadline/cancel and engine-free fractional-prefix reconstruction. Actual native loader, immutable host launch and store route remain unqualified. |
| OT-062 passive archive preflight | `experiments/lt1_diagnostic/archive_preflight.py`; [notice/qualification packet](research/ot062-lt1-qualification-packet.md) | `test_lt1_archive_preflight.py`: invented malformed archives, bounds, hidden metadata and exact notice-inventory/lock binding. Root checks do not fetch, extract or install packages; native qualification remains separate. |
| OT-062 proposed headless payload selection | `experiments/lt1_diagnostic/payload_selection.py`; [selection/runtime record](research/ot062-lt1-qualification-packet.md) | `test_lt1_payload_selection.py`: exact inventory/profile/report bindings, explicit exclusion, notice preservation and rejected authority promotion. Selection remains metadata-only; no staging or native loading. |
| OT-062 frozen data stager | `experiments/lt1_diagnostic/frozen_setup.py`, `setup_payload.py`; [setup packet](research/ot062-lt1-setup-packet.md) | `test_lt1_frozen_setup.py`, `test_lt1_setup_payload.py`, `test_lt1_setup_process.py`: invented data/archive materialization, descriptor/marker races, schema/limits and owned stops. No actual native setup or automatic receipt/execution admission. |
| OT-062 private retention controls | `experiments/lt1_diagnostic/retention.py`; [private controls](research/ot062-lt1-private-controls.md) | `test_lt1_retention.py`: invented expiry, copy/revision origins, policy/predecessor preservation, backup/hold/context blockers and false authorities. No private-file access, removal, scheduler or native host/erasure qualification. |
| OT-062 host boundary and removal fixtures | `experiments/lt1_diagnostic/host_boundary_probe.py`, `host_boundary_fixture.py`, `removal.py`, `control_identity.py`; [record](research/ot062-lt1-host-removal.md) | `test_lt1_host_boundary.py`, `test_lt1_removal.py`, `test_lt1_removal_process.py`: pure allow/deny/process-schema controls, exact invented quarantine/unlink, malformed inputs, descriptor/journal/namespace changes and owned stops. Actual Darwin sandbox qualification is explicit; all production authorities and effective-erasure clearance remain closed. |
| OT-062 native/recovery evidence preparation | `experiments/lt1_diagnostic/host_context.py`, `native_preflight.py`, `recovery_evidence.py`; [record](research/ot062-lt1-native-recovery.md) | `test_lt1_host_context.py`, `test_lt1_native_preflight.py`, `test_lt1_recovery_evidence.py`: mocked fixed collector, byte-only command/environment/source/reader binding and invented scoped absence/coverage/deadline/history controls. No automatic host capture, Node, actual deletion or admission. |
| OT-062 owned pre-start and recovery observations | `experiments/lt1_diagnostic/native_launcher.py`, `native_supervisor.py`, `recovery_probe.py`; unchanged shared supervisor code; [record](research/ot062-lt1-prestart-recovery-probe.md) | `test_lt1_native_launcher.py`, `lt1_prestart_fixture.py`, `test_lt1_recovery_probe.py`: mocked native packet binding, late owner/source/byte refusals, actual fixed Python stdio/environment/owned stops, mocked recovery queries and fresh exact-file readback. Explicit real recovery capture stays private; no automatic Node, scope approval or removal. |
| OT-062 correlated attempt/recovery readback | `experiments/lt1_diagnostic/native_readback.py`, `recovery_readback.py`; [record](research/ot062-lt1-evidence-readback.md) | `test_lt1_native_readback.py`, `test_lt1_recovery_readback.py`: exact invented packet/journal/process binding through the unchanged reader, incomplete prefixes, copy/provenance/history/interval mapping and conservative timing. No automatic OS query, native qualification, proposal saving or removal. |
| OT-062 entry observations and private review bundles | `experiments/lt1_diagnostic/entry_observation.mjs`, `entry_readback.py`, `review_bundle.py`; [record](research/ot062-lt1-entry-review-bundle.md) | `test_lt1_entry_readback.py` / `lt1_entry_observation.test.mjs`: invented strict frames, canonical grants/time, exact entry/parent bindings and empty production-observation gate. `test_lt1_review_bundle.py`: fresh invented private bundles, intent/publication/replay, inherited origins/holds, stale assessments and whole-bundle unadmitted removal requests. No automatic native launch/transport or private-pilot changes. |
| OT-062 entry handoff and copy registration | `experiments/lt1_diagnostic/entry_handoff.mjs`, `handoff_readback.py`, `bundle_registration.py`; [record](research/ot062-lt1-handoff-copy-registration.md) | `test_lt1_handoff_readback.py` / `lt1_entry_handoff.test.mjs`: invented bounded frame/ACK, EOF/backpressure/deadline/cancel/cleanup and byte/source readback. `test_lt1_bundle_registration.py`: fresh metadata bundle-copy proposals, exact base/history/origins/holds, allocation bounds and late namespace/source refusal. No native launch, register activation, coverage or removal admission. |
| OT-062 dedicated channels and whole-bundle cycle | `experiments/lt1_diagnostic/entry_channels.mjs`; [record](research/ot062-lt1-channel-bundle-cycle.md) | `test_lt1_entry_channels.py`: real tooling-Node process channels, EOF/deadline/cancel and owned cleanup. `test_lt1_bundle_removal_cycle.py`: fresh parent publication/registration and exact pinned input validation before the unchanged fixture-only owned removal phase; separate actual worker isolation, closed production gate and strict prefix readback. No actual native qualification or private-data erasure. |
| OT-062 owned transport and bundle reconciliation | `experiments/lt1_diagnostic/entry_transport.py`, `entry_exec.py`, `bundle_reconciliation.py`; [record](research/ot062-lt1-owned-transport-reconciliation.md) | `test_lt1_entry_transport.py`: direct same-PID inherited channels under the shared owner, bounded frame/ACK/EOF and cleanup. `test_lt1_bundle_reconciliation.py`: exact retained registration/removal bindings, complete-only allocated-copy absence proposals and incomplete preservation. No native route, register activation or effective erasure. |
| OT-062 tooling host and removal evidence | `experiments/lt1_diagnostic/host_entry_probe.py`, `host_entry_fixture.mjs`, `reconciliation_packet.py`; [record](research/ot062-lt1-tooling-host-removal-evidence.md) | `test_lt1_host_entry.py`: bounded validators/profile controls; explicit actual OS probe separately. `test_lt1_reconciliation_packet.py`: actual owned invented-removal receipts, durable intent/publication/reopen, conservative separate copy accounting and retained partial evidence. No selected-runtime execution, active register or effective erasure. |
| OT-062 candidate host plan and packet cleanup | `experiments/lt1_diagnostic/native_host_plan.py`, `packet_cleanup.py`; [record](research/ot062-lt1-candidate-host-packet-cleanup.md) | `test_lt1_native_host_plan.py`: exact static candidate/profile/source/roots, no native start or authority transfer. `test_lt1_packet_cleanup.py`: exact published-packet inventory, historical/current context separation, conservative optional accounting and fixture-only owned removal. No production admission or effective private erasure. |
| OT-062 entry continuation and packet-copy reconciliation | `experiments/lt1_diagnostic/native_entry.py`, `native_entry.mjs`, `packet_reconciliation.py`; [record](research/ot062-lt1-entry-continuation-packet-reconciliation.md) | `test_lt1_native_entry.py`: prepare-only source/profile contract, early exact gates and owned invented FD3/4 continuation. `test_lt1_packet_reconciliation.py`: exact retained accounting, complete-only allocated-copy proposals, incomplete preservation and live rechecks. No new native launcher, native qualification or effective private erasure. |
| OT-062 owned version-2 LT1 route and matched host controls | `experiments/lt1_diagnostic/native_route*`; [route and assessment](research/ot062-lt1-native-route.md) | `test_lt1_native_route.py`: fixed invented launcher/shim/CLI/worker sessions, owned-buffer readback, exact process/control bindings, failure prefixes and coordinator-loss cleanup. `test_lt1_native_host.py`: paired grant/physical-root preflight, canary/listener witnesses, matched controls and conservative cold reading. The separately invoked Mac tooling experiment is outside root CI and does not qualify selected-runtime bootstrap. Actual native setup/execution and effective private erasure retain separate gates. |
| OT-062 ordinary loader controls | `experiments/lt1_diagnostic/native_route_loader_tooling.py` / `.mjs`, fixed module/addon sources; [route record](research/ot062-lt1-native-route.md) | `test_lt1_native_loader.py`: portable fixed-source/toolchain/report controls and ordinary module fixtures. Compilation and actual Mac validity/base/twin experiments are explicit and outside root CI. No selected-runtime, native-model or host-qualification admission follows. |
| OT-062 original attempt-tree removal | `experiments/lt1_diagnostic/native_tree_removal*`, `native_tree_reconciliation.py`, shared `native_attempt_namespace.json`; [route record](research/ot062-lt1-native-route.md) | `test_native_tree_removal.py`: actual owned removal of original bounded output/evidence trees and exact immutable packet roots, partial/empty output/evidence data, phase-specific packet modes and sibling quarantine, namespace/source/outer counterexamples, crash/deadline prefixes, authority withdrawal, code relocation and exact unsaved copy proposals. Historical flat removal stays unchanged; no real private-data, backup/snapshot or physical-erasure operation is covered. |
| OT-062 mixed historical-directory leaf removal | `experiments/lt1_diagnostic/historical_leaf_removal.py`; [private controls](research/ot062-lt1-private-controls.md#one-leaf-in-a-mixed-historical-directory) | `test_lt1_historical_leaf_removal.py`, `test_lt1_historical_leaf_process.py`: invented exact one-file requests, immediate sibling preservation, bound request/journal/outer readback, replacement/link/namespace refusals and actual owned cancellation/deadline prefixes. Existing-data removal, copy/recovery completeness, native qualification and effective erasure remain separately gated. |
| Internal OT-060 installed developer candidate | `scripts/build_sdk.py`, `packaging/sdk/`, `experiments/shared_services/installed.py`; [installed guide](installed-sdk.md) | `test_installed_sdk.py`, `sdk_ownership_probe.py`, `sdk_cancel_probe.py`, `sdk_early_cancel_probe.py`: noneditable wheels outside checkout, MMTT run/retry/move/read, passive M4 and failed readers, wrapper A/B provenance, incompatible readers, poisoned lookup/cache, unsafe output/FIFO refusal, controlled installed/early cancellation and owned child cleanup. Native M4 success, general upgrades and other-host qualification remain open. |
| Explicit installed M4 successor | `experiments/m4/installed_study/`, `experiments/shared_services/installed_m4.py`, `scripts/prepare_m4_runtimes.py`; [candidate guide](installed-m4.md) | `test_installed_m4.py`: preserved scientific criteria/conditions, reviewed selectors, inert profile/version/provenance consistency, actual stage ownership and FIFO refusal. `test_installed_sdk.py` covers source/data-wheel registration and missing-attachment refusal without native setup. Actual native checks use the separately reviewed native/observer overlays and the [preselected verification record](research/ot060-native-m4.md); source-checkout recorder tests remain distinct from installed scientific execution. |
| Thin installed project GUI and formative packet | `packaging/sdk/opent1d_lab/_gui*`, `gui.py`, `study_packet.py`; [GUI guide](installed-gui.md) | `test_installed_gui.py`: controlled admission, paths, report copies, HTTP deadlines/authentication and lifecycle; `test_installed_sdk.py`: actual installed GUI/CLI MMTT plan/parent/attempt parity, report downloads and relocation. `test_installed_gui_frontend.py` / `installed_gui_frontend.mjs`: reproduced parent/readiness/report identity regressions. `test_shared_gui_packet.py`: reference bindings, unchanged source, unanswered observations and tampering. `_gui_assets/research.js` owns the three-screen presentation; `tests/browser/three-screens.spec.mjs` exercises editor preservation before autosave, primary guided actions, keyboard/reflow, active cancellation, used-plan identity and late report navigation. Actual native GUI/browser and agent checks are separate evidence in the [selected record](research/ot065-072-shared-gui.md), not human sessions. |
| Shared MMTT estimator and paired sensitivity | `experiments/observation_analysis/` | `test_observation_estimator.py`: separate RK4/Decimal references and unit covariance; `test_observation_import.py`, `test_observation_workflow.py`: intake, CLI, interrupted evidence and reconstruction. |
| Synthetic OT-068 method and timing studies | `experiments/mmtt_methods/`, [method protocol](research/ot068a-mmtt-method-protocol.md), [replication](research/ot068-replication-results.md) | `test_mmtt_methods.py`, `test_mmtt_replication.py` cover development controls, independent integration, moments, masking, late observations, failed draws and replay. Full research evaluations run separately. |
| Reduced MMTT measurement schedules | `experiments/mmtt_sampling/`, reused `experiments/observation_analysis/analysis.py` | `test_mmtt_sampling_masking.py`, `test_mmtt_sampling_estimator.py`, `test_mmtt_sampling_comparison.py`, `test_mmtt_sampling_workflow.py`: masking, shared estimator boundary, descriptive comparisons and saved workflow. |
| Installed/shared sampling extension | `experiments/shared_services/sampling.py`, installed facade/CLI and GUI; [integration record](research/installed-mmtt-sampling.md) | `test_sampling_services.py`: exact native parity, development seal, nested child/draw association and moved reconstruction. `test_sampling_capabilities.py`: strict descriptor v1/v2/v3. `test_installed_sampling.py`: noneditable wheel, four controls, shared GUI/CLI IDs, cancellation/owned cleanup, downloads, tampering and restart/relocation. `tests/browser/installed-sampling.spec.mjs`: actual installed Chromium flow with native child display/download and withdrawal. No numerical core or OT-059 fixture changes. |
| Editable installed studies | `experiments/shared_services/workbench.py`, `_gui_drafts.py`, `_gui_inputs.py`, `drafts.js`; [guide](installed-gui.md#edit-save-and-recover-a-study) and [record](research/editable-workbench.md) | `test_workbench_drafts.py`: immutable byte/revision history, CAS, interrupted writes, corruption, diagnostic bounds and copies. `test_workbench_installed.py`: actual noneditable own MMTT/sampling/M4 intake, native parity, source refusal, parent preservation and restarted/moved concepts. `installed_gui_frontend.mjs`: late-response/upload, picker, safe-seed and conflict regressions. `tests/browser/workbench.spec.mjs`: own files, autosave/focus, restart, conflicts, correction, derivation and keyboard/reflow. |
| Concept v1 MMTT desktop workflow | Installed `_gui_assets/workbench*.js`, `workbench*.css`, `_gui_state.py`, `packaging/desktop/`; [guide](installed-gui.md#concept-v1-study-workbench) and [shell decision](decisions/0114-concept-v1-desktop-workspace.md) | `test_concept_execution.py` / `workbench_execution.mjs`: exact revision/plan selection, delayed replies, recovery, cancellation and retained retries. `tests/browser/concept-v1.spec.mjs` / `concept-results.spec.mjs`: installed editing, native results, prospective comparison/refusal, downloads and reflow. `test_concept_desktop.py`: controlled packaging/owner cleanup. `tests/desktop/mac.spec.mjs` requires an actual freshly built Mac app; root tests do not supply that artifact evidence. |
| Frozen variants and plan comparisons | `experiments/shared_services/comparisons.py`, `comparison_tasks.py`, `comparison_reports.py`, `comparisons.js`; [SDK](installed-sdk.md#reproducible-variants-and-frozen-plan-comparisons), [workbench](installed-gui.md#compare-variants-and-frozen-plans) and [record](research/workbench-comparisons.md) | `test_plan_comparisons.py`: independent constant/trajectory oracles, complete failure/unattempted support, fixed attempts, prefix/unfinished isolation, leases and source binding. `test_installed_comparisons.py`: real noneditable Python/CLI/HTTP, sampling/allocation, supported M4 refusal, downloads/restart/relocation and exact snapshot replay. `installed_gui_frontend.mjs` and `tests/browser/comparisons.spec.mjs`: delayed verification/selector status, roster recovery and actual installed flows. Native M4 success requires its separately recorded exact-artifact rehearsal. |
| Local GUI and HTTP lifecycle | `experiments/gui/server.py`, `service.py`, route managers and `static/` | `test_local_gui.py`, `test_gui_observations.py`, `test_gui_sampling.py`: local HTTP, jobs, cancellation, reports and tampering. `test_gui_observation_frontend.py`, `test_gui_sampling_summary.py` and other frontend wrappers exercise their controlled fixtures with Node where declared. |
| Internal two-MMTT candidate and reader transition | `reader_compatibility.py`, both compatibility JSON packets, `comparisons.py`, `scripts/build_sdk.py`, `scripts/qualify_reader_candidate.py`; [candidate guide](internal-mmtt-candidate.md) | `test_reader_transition.py`: exact historical and M3-era predecessors/current successor, unchanged evidence and independent constant-input arithmetic. `test_reader_qualification_policy.py`: distinct policy selection and exact packet binding, including the integrated qualification caller. `test_internal_candidate.py`: actual two-task wheel, facade/bootstrap/HTTP refusals, readonly reports and restart. `test_sampling_capabilities.py`: exact descriptor rosters. Controlled DOM and `tests/browser/internal-candidate.spec.mjs`: capability UI and relaunch/reflow. Exact clean A/B artifact qualification runs separately; native/connected upgrades, clean-host and intended-user acceptance remain open. |
| Integrated M4/connected internal candidate | `scripts/qualify_integrated_candidate.py`, `scripts/integrated_candidate_probe.py`, descriptor 5; [integrated guide](internal-integrated-candidate.md) | `test_integrated_candidate.py`: whole scientific payload parity across descriptors 3/4/5, actual installed SDK/CLI/HTTP missing-attachment failure, all slots/rows, prefix/restart/relocation and legacy execution refusal. Strict capability and controlled DOM checks; `tests/browser/integrated-candidate.spec.mjs`: installed candidate controls, downloads, retained failure and relaunch. Actual-host native/reference/parity/connected/cancellation/relocation qualification is separate from root and hosted checks; native reader migration and intended-user acceptance remain open. |
| Connected synthetic study | `experiments/shared_services/connected*.py`, `connected_protocol.json`, installed facade and `connected.js`; [protocol](decisions/0088-connected-synthetic-observation-study.md) and [record](research/connected-synthetic-study.md) | `test_connected_study.py` / `connected_fixtures.py`: independent analytic forward fixture with actual inverse/sampling arithmetic, units, mismatch algebra, missing data, first attempts, interrupted materialization, tampering and exact prefix/relocation. `test_installed_connected.py`: noneditable Python/CLI/HTTP and genuine absent-runtime failure. `installed_gui_frontend.mjs` and `tests/browser/connected.spec.mjs`: selection/report identity, stale responses, explicit stage actions, restart, keyboard and narrow reflow. Actual native forward-to-inverse qualification uses separately reviewed M4 roles outside root CI. |
| File and process primitives | `experiments/platform_files.py`, `platform_process.py`, `experiments/gui/windows_process.py` | `test_regular_file_snapshots.py`, `test_windows_primitives.py`: stable reads and platform boundaries. `test_windows_launch.py`, `test_windows_source_admission.py`: current/base interpreter selection and source-only MMTT guards. Process callers also need their lifecycle tests, for example `test_local_campaign_process.py`, `test_maintained_campaign_process.py`, `test_task_setup.py`; host-specific cases can skip. |
| Campaigns, catalogue and durable archives | `experiments/campaigns/`, `maintained_campaigns/`, `catalogue/`, `durable_archives/`, `historical_readers/` | `test_local_campaigns.py`, `test_maintained_campaigns.py`, `test_experiment_catalogue.py`, `test_durable_archives.py`, `test_historical_readers.py`: scheduling, eligibility, reconstruction and reader compatibility, with synthetic/fixture inputs. |
| M0/M1/M2 and controller work | `experiments/m0/`, `m1/`, `m2/`, `p1_external/`, `c1/` | Root `test_m1_contracts.py`, `test_m1_artifacts.py`, `test_m2.py`, `test_p1_external.py` and `test_c1_*.py` cover their declared contracts/fixtures. Separately selected native tests and numerical runs in the task guides verify actual engines. |
| Shared installed M3 comparison | `experiments/shared_services/forecasting.py`, `forecasting_context.py`, descriptor 6; [guide](installed-m3.md) | `test_m3_services.py`: frozen resources, passive intake, long failed prefixes, mismatches, unknown readers and recovery. `test_installed_m3.py`: actual noneditable direct/installed parity, retry/derivation, missing/nonfinite failure, cancellation and physical-removal relocation. `tests/browser/m3-workbench.spec.mjs`: actual installed correction/freeze/run/download/reopen/reflow. Original M3 readers and separate estimator verification remain authoritative. |
| M3 forecasting | `experiments/m3/` | Root `test_m3_artifacts.py`, `test_m3_researcher_study.py`, `test_m3_comparison_study.py` and source-specific families cover declared intake, causal/artifact and report contracts. Native estimator execution uses the separate M3 guide/environment. |
| M4 secretion and kinetic studies | `experiments/m4/` | Root `test_m4_researcher_workflow.py`, `test_m4_secure_study.py`, `test_m4_comparison_run.py` and study-specific families cover bounded configuration, execution/report fixtures and compatibility. Task-specific `test_numerical.py` files select their documented native environment. |
| M5 prognostic tasks | `experiments/m5/` | `test_m5_researcher_workflow.py`, `test_m5_native_rehearsal.py`, `test_m5_release_preflight.py`: frozen supplied-model task, synthetic rehearsal and conditional preflight. These do not verify human predictive validity. |
| Desktop admission, Windows packaging and publication | `experiments/desktop/`, `scripts/build_windows_installer.py`, `scripts/publication_ci_scope.py` | `test_packaged_admission.py`, `test_admission_exit_observation.py`, `test_packaged_runtime.py`, `test_windows_packaging.py`, `test_publication_security.py`: owned lifecycle, runtime identity, staging/refusal and allowed execution scope. Actual installer lifecycle needs the separately recorded host/artifact checks. |
| Internal Apple Silicon MMTT candidate | `scripts/build_mac_app.py`, `packaging/mac/`, shared desktop/runtime and GUI capability gates | `test_mac_contract.py`, `test_mac_packaging.py`, `test_mac_probe.py`: v2 capabilities, source/runtime closure, binary inspection and adverse QA transitions. `tests/mac_app_probe.mjs` exercises an actual freshly built app; `tests/mac_launcher_probe.py` checks native Quit callbacks. The [candidate guide](mac-mmtt-candidate.md) owns the handoff scope. |

Shared file/process helpers, archive readers and the MMTT analysis core have multiple callers. Assign one implementation owner when changing one of these boundaries, identify every affected caller and preserve source-identity inventories. Do not treat a successful fixture test as proof that the listed runtime or platform was exercised.

## Task and review handoff

Keep one bounded task description in the existing issue or PR; use the repository templates rather than a second planning guide. Before implementation, record:

- The problem and minimal synthetic reproduction, or the unsupported claim and primary source; link the applicable roadmap item.
- The intended behavior, bounded scope and exclusions, files/components affected and anything reused.
- The contracts to preserve: units, timing, causal inputs, source ancestry, failure denominators, frozen results/tolerances, archive readers, runtime selection and rights, as applicable.
- Acceptance cases and a counterexample that could disprove the fix; select relevant checks from the source and test map.

For concurrent writing, use isolated worktrees with explicit file boundaries. Start with at most two implementation changes at once and one owner for shared interfaces. A separate technical reviewer inspects the final diff and relevant callers, challenges the acceptance cases and tries useful counterexamples. Agent review does not establish independent scientific validation. Routine fixes need no extra design approval; changes to shared architecture or scientific conventions need a short [decision record](decisions/README.md).

The repository skills at `.agents/skills/scientific-numerical-change/SKILL.md` and `.agents/skills/verify-change/SKILL.md` provide focused workflows pointing back to the canonical guides. Use the scientific workflow when a change affects numerical behavior or interpretation, and verification for selecting and reporting checks. The [AI-development trial record](research/ai-development-trial.md) records observed review cases and limitations; do not claim productivity gains from an unmeasured workflow.

Hand the reviewer a concise evidence packet: revision and dirty state, changed behavior, commands actually run with outcomes and skips, retained output locations, unresolved checks and risks, and any baseline/tolerance proposal. The reviewer records the revision reviewed, counterexamples attempted, findings and their disposition. Identify one integration owner for final verification under the policy below; other agents run targeted checks during development. Documentation-only changes use local style/link/docs checks and the full suite in required CI. Other changes retain the final local full check; native changes also need the appropriate task-specific numerical checks. Report software checks, numerical evidence and remaining external acceptance separately.

## Check a change

Choose verification from the changed boundary, using the repository entry point
shared by local checks and CI.

### Documentation-only changes

This applies to prose, non-executable repository guidance (including `AGENTS.md`
and `SKILL.md`), documentation navigation and non-executable documentation assets.
Changes to executable code, notebook code cells or examples executed by tools/tests,
build/test/publication code or configuration, dependencies, scientific contracts,
fixtures, frozen reference values or tolerances use the affected-behavior workflow even when their files
live under `docs/`. Declarative documentation navigation is covered by the
documentation-only route.

Run locally:

```sh
uv sync --locked
uv run --locked python scripts/check.py --stage style
uv run --locked python scripts/check.py --stage docs
```

The style stage checks formatting, metadata and navigation. The clean strict
documentation build checks internal document links and anchors; unresolved
references fail the build. Check relative links in unpublished guidance, such
as `AGENTS.md`, `.agents/` and `.github/` Markdown, separately because those
files are not included in the Sphinx site. Check changed external links against
their source as appropriate; the [external-link procedure](#individual-checks)
remains available and network failures must not become unrelated merge blockers.

The full suite runs through the existing required CI on the final PR revision.
All required families, including root tests and browser/platform checks, must
succeed before merge. This exception changes local verification only: do not
skip CI families, change workflow path filters or bypass `Repository checks`.
Do not start a second full local run merely to duplicate that CI result. At
handoff, report local check results and the exact required CI run/status; if CI
has not run or is still pending, say so rather than claim full verification.

### Other changes

Run affected tests during development and assign the final full local check on
the integrated revision to one owner:

```sh
uv run --locked python scripts/check.py
```

The default command retains the full order. For a bounded change, select one
family explicitly:

```sh
uv run --locked python scripts/check.py --stage style
uv run --locked python scripts/check.py --stage tests
uv run --locked python scripts/check.py --stage docs
uv run --locked python scripts/public_smoke.py --output results/ci/local-smoke.json
```

Style includes metadata and navigation checks; tests runs root unittest discovery;
docs performs the clean strict Sphinx build. For changes beyond documentation,
these focused commands do not replace the integration owner's final full local
check. The public smoke receipt needs a fresh
output path. It runs explicit synthetic CLI/HTTP, file and process cases on the
actual host, refuses unexpected skips/missing cases and installs no native runtime.
Windows selects its control-pipe and Job tests; Linux/macOS select POSIX lifecycle
cases. The HTTP fixture uses a separate temporary workspace and an explicit root
interpreter without making a virtual-environment symlink.

Windows source MMTT dispatch requires current CPython 3.12 in addition to the
declared root environment checks. Explicit no-site launches of that same current
interpreter use its verified base path to avoid a venv redirector creating the
worker before Job assignment. Actual membership, immediate cleanup and task
flows still need Windows execution; see [decision 0079](decisions/0079-windows-stdlib-worker-identity.md).

It checks Python tooling style, Markdown, YAML, citation metadata, navigation, documentation regression tests and a clean documentation build. Sphinx warnings, including unresolved document references, fail the build. The file checks include untracked, non-ignored files, so they also cover a first contribution before it is committed.

The Markdown configuration allows long prose lines and template checklists. It checks structure rather than imposing hard wrapping on research reports. The root suite also checks bounded contracts, artifact validation and analysis fixtures. It does not execute native physiology; run the isolated checks in the canonical tutorials as appropriate. Neither passing tooling tests nor native regression equality establishes biological validity.
The [public source policy](publication-security.md) limits the initial supported
exercise to the two synthetic MMTT tasks. Initial publication used disabled
Actions; later activation and exact hosted receipts are recorded in the
[security boundary](publication-security.md). Local results must not be reported
as hosted CI. The active `Root checks` job explicitly installs the selected Python 3.12, uv 0.11.16 and Node 24.22.1,
then runs style/documentation and standard-library boundary checks after four isolated
root-test shards succeed. The default local command still runs all stages and
all tests. The [CI reliability record](research/ci-reliability.md) owns the
measured partition, complete-selection checks and exact-run diagnostics. Its Node preflight
fails when Node is unavailable. Historical native jobs additionally require
literal private-repository/manual-dispatch guards and cannot run in a public
repository, even if a changed scope helper reports them enabled.

The root job keeps dependency caching off and a forty-minute limit. Cold
hosted runs before the editable-workbench tests took 19 minutes 38 seconds and
19 minutes 19 seconds, close to the former twenty-minute limit; the
[workbench record](research/editable-workbench.md) owns the measured extension.
The comparison run's 1,810-test phase took 1,471.308 seconds before a fixture
failure, leaving insufficient room for setup, documentation and boundary checks
within twenty-five minutes. The [comparison record](research/workbench-comparisons.md)
records the fixture correction and measured budget increase. The connected-study
run on `62c0a3c` reached the subsequent thirty-minute limit while its root tests
were still running; the [connected-study record](research/connected-synthetic-study.md)
records that cancelled hosted run and the forty-minute budget. Individual tests,
uncached tooling, scope guards and numerical criteria remain enforced.
No test family or native scope guard is removed. The job attempts to retain setup/check/boundary logs and a selected environment
receipt under `results/ci` for five days, including after a failed check. The
receipt distinguishes the checked-out source SHA, event SHA and PR-head SHA;
command timings remain in the logs. It does not dump environment variables or
upload experiment directories. Cancellation, runner loss or an early setup
failure can leave partial or missing diagnostics. Measure cold hosted runs before
changing timeouts, caching or parallelism; a local duration is not that benchmark.

Follow the [activation procedure](publication-security.md#activate-on-the-selected-public-destination)
to review the exact Action allowlist, enable the intended checks, obtain actual
PR/main results and only then require `Repository checks`. Source changes alone
do not activate GitHub settings. That stable result now aggregates the root job,
the complete four-shard root-test matrix, the Linux/macOS/Windows public-smoke
matrix, the three-shard Linux Chromium application family and
the Chromium/Firefox/WebKit documentation matrix. Every
family must succeed; cancellation or a missing result cannot pass the gate.
Dependency Review is also required on pull requests. Only its explicit skip on
`push` or `workflow_dispatch` is accepted; the other families must still succeed.
Native jobs remain outside its dependency roster. The existing Node fixtures
continue to provide separate controlled DOM checks. See [decision 0076](decisions/0076-public-check-families.md).

Run the real-browser family with the selected Node 24 and the locked root Python:

```sh
npm --prefix tests/browser ci --ignore-scripts --no-audit --no-fund
npm --prefix tests/browser run install:browser
npm --prefix tests/browser test
```

Set `PLAYWRIGHT_BROWSERS_PATH` to an absolute temporary browser-cache directory
first. For Linux system dependencies, run the complete bounded wrapper as root so its
supervisor can terminate owned apt descendants:

```sh
sudo --preserve-env=PLAYWRIGHT_BROWSERS_PATH -- "$(command -v node)" \
  tests/browser/install-browser.mjs --with-deps chromium
```

Use an ephemeral, dedicated browser cache; this command does not launch the app
as root. System
dependencies and browser download share a 300-second budget and log separate
phases. The ephemeral hosted browser runners select the official Ubuntu archive
for the exact Azure mirror URI and retain authenticated, fail-closed APT setup;
see the [bounded CI record](research/ci-reliability.md#selected-implementation). The
suite uses Playwright 1.64.1, one Chromium worker, no retries and 27 synthetic
checkout/installed task, failure, concept and reopen cases. CI partitions those
cases into three isolated jobs, retaining one worker per job, zero retries and
an eight-minute budget per shard. Complete whole-file groups are selected by
`OPENT1D_BROWSER_SHARD=1/3` (or `2/3`, `3/3`) with
`--config application-ci.config.mjs`; both configured and recursively present
application specs must be assigned exactly once. The default local combined suite retains the
M3 increment's twelve-minute ceiling; the separate documentation engines keep
fifteen-minute jobs and five-minute test budgets. The
[M3 integration record](research/installed-m3.md#hosted-chromium-correction)
records the actual pending-action/synchronization defect and its regression.
Synthetic screenshots, traces, logs and failure workspaces are under
`output/playwright/`. The separate required browser matrix runs the
[documentation browser checks](documentation-publication.md#browser-regression-checks)
in a separate output directory, with a five-minute CI budget for each engine.
All three documentation engines must pass the required gate. The guide includes
installation and local commands. Additional browser/platform coverage, Windows browser
shutdown and OS/release qualification require separate evidence; configured jobs
do not establish hosted passes.

## Preview the documentation

```sh
uv run --locked python scripts/check.py --stage docs
uv run --locked python -m http.server 8000 --bind 127.0.0.1 --directory _build/html
```

Open `http://127.0.0.1:8000/docs/index.html`. Stop the server with Ctrl+C. You can open `_build/html/docs/index.html` directly for reading; use the local server for search and browser-loaded assets.

Rerun `scripts/check.py --stage docs` after changes to refresh the preview. It replaces the generated HTML directory, including old pages and downloads. A direct Sphinx rebuild does not remove all obsolete output, even with `-E -a`; use this clean documentation stage before sharing or publishing the site. Before merge, also complete the applicable local checks and required CI above.

Markdown files are the canonical content on GitHub and in the generated site. Sphinx, MyST and the external table of contents build root documents and `docs/` together. List each new public guide explicitly in `docs/_toc.yml`; the repository check catches missing entries. Do not create a second copy of the README or roadmap.

The site includes only the listed pages. Data, results, build outputs and hidden directories are excluded from page discovery. Sphinx does not honor `.gitignore`, so those exclusions are configured separately. Review explicit includes, images and downloadable asset links as well: they can copy a file into the site even when it is not a page.

The research report's Mermaid diagram uses a pinned browser library from jsDelivr and requires network access to render. The document text, navigation and search are served locally.

The [M3 tutorial](m3-tutorial.md) owns the separately locked statistical-estimator environment and synthetic forecast checks. Repository tests also validate M3 contracts and artifacts; native estimator execution remains separate, as do all original physiological regression jobs.

For CI diagnosis, a complete root selection can be listed without execution:

```sh
uv run --locked python scripts/root_tests.py --shard 1/4 --list
uv run --locked python scripts/check.py --stage tests --test-shard 1/4
```

Use all four shards to cover the full suite. The default full command never
accepts an implicit partial selection. Root receipts under `results/ci/` bind
the source and selected IDs and record failures and skips. For rerun status,
use the [exact-run diagnostic](research/ci-reliability.md#check-provenance-and-verification-handoff);
a successful latest attempt can coexist with stale failed entries in the PR UI.

## Individual checks

```sh
uv run --locked ruff check docs/conf.py scripts tests experiments packaging
uv run --locked ruff format --check docs/conf.py scripts tests experiments packaging
uv run --locked python -m unittest discover -s tests -v
uv run --locked cffconvert --validate
```

External links can be checked separately:

```sh
uv run --locked sphinx-build -E -a -b linkcheck -c docs . _build/linkcheck
```

Review `_build/linkcheck/output.txt`. Some publishers and private repositories reject automated requests. Investigate those results and retain a narrow, documented exception only when needed. Network availability must not become an unrelated pull-request merge blocker. Internal references are checked in the required HTML build.

## Dependencies

Use `uv add --group dev PACKAGE` for a justified new repository tool. Commit both `pyproject.toml` and `uv.lock`, and run the full checks. To update an existing tool, use `uv lock --upgrade-package PACKAGE`, then `uv sync --locked` and the same checks.

Review dependency changes for compatibility and workflow impact. GitHub Actions
are pinned to full commit hashes with readable release comments. The recognized
`.github/dependabot.yml` prepares monthly grouped updates for root uv tooling and
Actions, with at most three open update PRs per ecosystem. Root uv excludes
`experiments/`, `packaging/` and `tests/`; it does not maintain historical native
locks or browser/package fixtures. Merging this configuration to the default
branch enables that update service; its [observed hosted discovery and refresh runs](publication-security.md#prepared-dependency-updates-and-pr-review)
are recorded separately from repository verification.

Both groups accept only minor/patch version updates, and each ecosystem also
ignores all SemVer-major version updates. A group filter alone leaves unmatched
updates eligible for individual PRs. Major upgrades require a separate manual
proposal with compatibility checks, including the Action SHA allowlist where
applicable; no update is automatically merged. These are
[separate Dependabot options](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference#groups).

The read-only PR dependency job blocks introduced high/critical advisories in
runtime, development and unknown scopes. It posts no PR comments and applies no
license policy. After the pinned official action succeeds, a bounded API guard
requires every comparison page to be warning-free and its full dependency and
advisory inventory to match the action's scanned output. HTTP, pagination, JSON,
warning/deadline or inventory errors fail the job. No local test proves hosted
uv dependency-graph coverage; that needs a safe root-lock delta and a disposable
known-vulnerable negative PR. See [the security boundary](publication-security.md#prepared-dependency-updates-and-pr-review)
and [decision 0078](decisions/0078-dependency-review-completeness.md).

## Documentation conventions

Use a clear title and short sections. Prefer relative links to repository files, primary sources for scientific claims and explicit status for proposed features. Add an explanation of units and assumptions when an example depends on them.

Write public guides and research reports in English. The reports under `docs/research/` and the historical `docs/research/internal-verification-results.md` report have been translated; their English file names now share the existing research directory. Maintained links use the new paths; section anchors remain for compatibility within each report. Historical file URLs change with this move. Preserve dated findings, numerical values, source references and evidence limits when translating. All articles, interface labels and generated index/search pages use English, checked by the rendered-HTML regression test. Private usability-session cards may still be generated in Dutch as described in the session guide.

The M1 and M2 tutorials each own their runnable workflow. How-to guides explain specific tasks, reference pages define exact contracts and explanations describe design choices. Avoid documenting a hypothetical API as if it already exists.
