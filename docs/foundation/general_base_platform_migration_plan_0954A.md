# 0954 General Base Platform Migration Plan

## Purpose

This plan moves Xiaobei from the current art-first workbench and legacy 12-card route toward a general base platform with pluggable subject packs. The plan keeps the existing `xiaobei-core` repo and preserves the art route as the first `subject_pack/art`.

## Stage Route

| Stage | Type | Goal | Source Modification |
| --- | --- | --- | --- |
| 0954A | scope contract | Define core, art subject pack, compatibility, render block, provider patch, action event, tool binding, and output package boundaries. | Docs, audit, validator only |
| 0954B | skeleton apply | Create `platform_core`, `subject_packs/art`, and `compatibility` directory skeletons with README/contracts. | Additive skeleton only |
| 0954C | render_blocks registry minimal apply | Introduce minimal core render block registry contract and local adapter tests. | Additive core module |
| 0954D | art subject_pack extraction apply | Move art-specific prompts/templates/rubrics/tool binding declarations into `subject_packs/art`. | Additive extraction with compatibility references |
| 0954E | legacy card_updates compatibility smoke | Prove `card_updates` and 0952F 12 cards map to `legacy_card_block` without breaking componentGrid. | Smoke only |
| 0954F | art lesson_design end-to-end smoke | Run one art lesson-design path through core + art pack + compatibility surface, with teacher confirmation gates. | Smoke only |
| 0954G | second subject feasibility contract | Evaluate whether a second subject can use the same core without copying art assumptions. | Contract only |

## Migration Principles

1. Do not create a new repo.
2. Keep `xiaobei-core` as the platform root.
3. Keep the art route working as the first subject pack.
4. Keep 0952F/0952G routes runnable through compatibility adapters.
5. Treat old cards as compatibility blocks, not as deleted or failed work.
6. Move subject wording, prompts, rubrics, and templates out of core.
7. Require teacher confirmation before candidate patches, generated blocks, or package artifacts become final.
8. Keep provider, memory, Feishu, scoring, export, deploy, and seal disabled until a later explicit stage.

## 0954B Entry Criteria

0954B may begin only if 0954A validation passes with:

```text
final_status=GENERAL_BASE_PLATFORM_SCOPE_CONTRACT_PASS
recommended_next_stage=0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY
frontend_modified=false
backend_modified=false
endpoint_created=false
provider_called=false
seal_performed=false
```

## 0954B Expected Directory Skeleton

0954B should create empty or README-only directories:

- `platform_core/`
- `platform_core/render_blocks/`
- `platform_core/action_events/`
- `platform_core/provider_candidate_control/`
- `platform_core/output_package/`
- `subject_packs/art/`
- `subject_packs/art/prompts/`
- `subject_packs/art/rubrics/`
- `subject_packs/art/tool_bindings/`
- `subject_packs/art/render_templates/`
- `compatibility/card_updates/`
- `compatibility/legacy_component_grid/`

0954B should not rewrite the existing workbench UI.

## Risk Controls

- Render-line risk: paused before more componentGrid patching.
- Provider risk: paused after 0952G_R1; provider execution not authorized here.
- Compatibility risk: legacy stays runnable until smoke proves replacement.
- Subject leakage risk: art-specific material moves under `subject_packs/art`.
- Export/scoring risk: output package model remains contract-only and formal export/scoring stay false.

## Recommended Next Stage

```text
0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY
```
