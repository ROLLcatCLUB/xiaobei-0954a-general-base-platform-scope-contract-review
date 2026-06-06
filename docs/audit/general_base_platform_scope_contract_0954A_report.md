# 0954A General Base Platform Scope Contract Report

## Conclusion

```text
0954A_GENERAL_BASE_PLATFORM_SCOPE_CONTRACT=GENERAL_BASE_PLATFORM_SCOPE_CONTRACT_PASS
recommended_next_stage=0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY
```

This round completed the general base platform scope contract and migration map. It did not modify frontend or backend source code.

## Scan Summary

The existing workbench already has:

- `frontend/workbench/index.html` as the active workbench entry.
- `workbench_dynamic_cards_v1.js` with current render block and action event patterns.
- `workbench_agent_runtime_client_v1.js` with browser-side runtime state, candidate, safety flags, and action event log.
- `workbench_preview_viewmodel_adapter_070G.js` with safe normalization and dangerous gates forced false.
- `agent_output_to_existing_workbench_adapter_0952F_R1.js` with the 0952F 12-card compatibility route and 0952G provider candidate patch surface.
- `backend/xiaobei_ai/workbench_agent_runtime.py` with dry-run guards, allowed/forbidden action sets, safety flags, state patches, and response wrapping.

The key decision is to stop deepening `card/componentGrid` as the main design surface. It remains compatibility only.

## Core / Art / Legacy Boundary

Core owns subject-neutral runtime, render blocks, candidate patch control, teacher confirmation, action event log, output package model, subject pack loading, tool binding registry, and audit validation.

Art owns curriculum profile, art lesson templates, knowledge pack, rubric schema, art tool bindings, render templates, prompt pack, and art output package templates.

Legacy compatibility keeps `card_updates`, `componentGrid`, the 0952F 12-card route, and 0952G candidate patch visible as compatibility blocks while the platform migrates.

## Migration Route

```text
0954A -> 0954B -> 0954C -> 0954D -> 0954E -> 0954F -> 0954G
```

0954B is the recommended next stage because the core/art/legacy boundaries are clear enough to create a directory skeleton without rewriting behavior.

## Boundary Flags

```text
new_repo_created=false
existing_repo_reused=true
frontend_modified=false
backend_modified=false
endpoint_created=false
provider_called=false
memory_read=false
memory_write=false
feishu_writeback=false
formal_scoring=false
formal_export=false
server_deploy=false
seal_performed=false
seal_allowed=false
```

## Files Created

- `docs/foundation/general_base_platform_scope_contract_0954A.md`
- `docs/foundation/general_base_platform_scope_contract_0954A.json`
- `docs/foundation/general_base_platform_module_boundary_0954A.json`
- `docs/foundation/general_base_platform_migration_plan_0954A.md`
- `docs/foundation/general_base_platform_directory_plan_0954A.json`
- `docs/audit/general_base_platform_scope_contract_0954A_report.md`
- `docs/audit/general_base_platform_scope_contract_0954A_result.json`
- `scripts/validate_general_base_platform_scope_contract_0954A.py`
- `docs/audit_packages/general_base_platform_scope_contract_0954A_manifest.json`
- `docs/audit_packages/general_base_platform_scope_contract_0954A.zip`

## Final Status

```text
final_status=GENERAL_BASE_PLATFORM_SCOPE_CONTRACT_PASS
recommended_next_stage=0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY
```
