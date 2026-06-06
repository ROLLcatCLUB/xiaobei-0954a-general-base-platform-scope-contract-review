# 0954A General Base Platform Scope Contract

## Status

```text
stage_id=0954A_GENERAL_BASE_PLATFORM_SCOPE_CONTRACT
line_id=0954_GENERAL_BASE_PLATFORM
stage_type=general_base_platform_scope_contract_only
final_status=GENERAL_BASE_PLATFORM_SCOPE_CONTRACT_PASS
recommended_next_stage=0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY
```

0954A pauses the current render-line deep patching work and opens the general base platform line inside the existing `xiaobei-core` repo. This stage is a boundary contract only. It does not modify frontend source, backend source, endpoints, provider calls, memory, Feishu, scoring, export, deploy, or seal state.

## Reviewed Inputs

- `frontend/workbench/index.html`
- `frontend/workbench/workbench_dynamic_cards_v1.js`
- `frontend/workbench/workbench_agent_runtime_client_v1.js`
- `frontend/workbench/workbench_preview_viewmodel_adapter_070G.js`
- `frontend/workbench/agent_output_to_existing_workbench_adapter_0952F_R1.js`
- `backend/xiaobei_ai/workbench_agent_runtime.py`
- `docs/foundation/workspace_block_contract_073E0.md`
- `docs/frontend_experience/workbench_markdown_renderer_v2_contract_070D2.md`
- `docs/audit/existing_workbench_runtime_product_decision_gate_0952F_R5_report.md`
- `docs/gates/provider_backed_runtime_control_contract_0952G.json`

## Frozen Lines

```text
0952H_RENDER_LINE=PAUSED
0952G_PROVIDER_LINE=PAUSED_AFTER_R1
0954_GENERAL_BASE_PLATFORM=START
0954A=DISPATCH_READY
```

0952H is paused because continuing to patch the old `card/componentGrid` surface would deepen the legacy coupling before the general platform boundaries are clear. 0952G provider dry-run work is paused after R1 until provider candidate patch control is defined as a platform module.

## Core Boundary

The general base platform core is the subject-neutral runtime and governance layer. It owns the contracts that every subject pack must obey:

1. `conversation_runtime`: teacher/assistant turn envelope, message format policy, safe markdown/structured content handling, and role boundaries.
2. `workspace_runtime`: current task, visible workspace state, right-side canvas/workspace state, and safe state patch intake.
3. `render_block_registry`: subject-neutral render block grammar, block type registry, legacy block adapters, and renderer capability declaration.
4. `action_event_log`: normalized event append model for teacher actions, provider-control events, candidate decisions, and blocked operations.
5. `candidate_patch_control`: candidate-only mutation model, teacher confirmation gate, card/block protection rules, and pending/accepted/rejected/locked state.
6. `teacher_confirmation_gate`: reusable rules that prevent provider output, generated blocks, exports, or package contents from becoming final without explicit teacher confirmation.
7. `output_package_model`: subject-neutral output package envelope, sections, artifact refs, package readiness, and export-blocking safety flags.
8. `subject_pack_loader`: loads subject profile, prompts, rubrics, tool bindings, render templates, and output templates without hardcoding art into core.
9. `tool_binding_registry`: controlled registry for optional tools by subject and stage, with no implicit provider, memory, Feishu, scoring, or export side effects.
10. `audit_validation_framework`: stage result JSON, validator scripts, audit package manifest, zip verification, and boundary flag checks.

Core must not include art-specific curriculum vocabulary, art prompt content, art rubric dimensions, textbook-specific knowledge, or art-only rendering templates.

## Art Subject Pack Boundary

`subject_packs/art` is the first subject pack. It keeps the current Xiaobei art route alive while preventing art assumptions from leaking into core:

1. `art_curriculum_profile`: art subject identity, grade bands, curriculum concepts, and lesson-design scope defaults.
2. `art_lesson_templates`: art-specific lesson, unit, public lesson, task sheet, and activity templates.
3. `art_knowledge_pack`: art textbook, resource, teacher profile, and knowledge references.
4. `art_rubric_schema`: art-specific rubric dimensions, process evaluation wording, and evidence policies.
5. `art_tool_bindings`: controlled bindings for art resources, image/asset workflows, and classroom material tools.
6. `art_render_templates`: art-facing render templates that consume core render blocks without changing the registry.
7. `art_prompt_pack`: prompts, examples, refinement instructions, and teacher-facing art question sets.
8. `art_output_package_templates`: lesson plan, student task sheet, rubric, courseware outline, and review package templates for art.

The current football miniature model and Chinese color lesson examples belong here as art examples or templates, not inside core runtime.

## Legacy Compatibility Boundary

Legacy compatibility is not deletion. The old card route remains runnable while the platform moves toward general render blocks:

1. `card_updates` stays as an accepted input/output compatibility surface.
2. `card_updates` maps to `legacy_card_block` in the render block layer.
3. `componentGrid` remains a short-term mount point for the existing workbench.
4. The 0952F 12-card experience continues to run through the adapter path.
5. 0952G provider candidate patch maps to `candidate_patch_block`.
6. Old cards are downgraded to compatibility blocks, not declared obsolete.

Compatibility modules may translate legacy shapes, but must not become the platform source of truth.

## Workspace Render Blocks

Workspace render blocks are the target surface for subject-neutral right-side composition. They inherit the 073E0 direction: agent output should become a controlled plan and safe block list, not raw HTML, CSS, JSX, script, or unbounded UI instructions.

0954 uses these block groups as the initial direction:

- `markdown_block`
- `field_group_block`
- `question_block`
- `table_block`
- `timeline_block`
- `material_block`
- `lesson_block`
- `semester_block`
- `evidence_block`
- `assessment_block`
- `goal_feasibility_block`
- `review_gate_block`
- `legacy_card_block`
- `candidate_patch_block`
- `action_bar_block`
- `output_package_block`

The existing `workbench_dynamic_cards_v1.js` render-block functions can be reused as evidence and short-term adapter code, but the future source of truth should live under `platform_core/render_blocks`.

## Provider Candidate Patch Control

Provider candidate patch control belongs in core because it is a teacher-confirmation and state-protection model, not an art feature.

The 0952G rules remain valid:

- Provider output is first shown as a candidate patch, not committed content.
- Teacher confirmation is required before card or block mutation.
- Locked, accepted, rejected, and pending items have explicit overwrite protections.
- Events may record provider intent and status, but must never record raw prompts, secrets, authorization, cookies, raw provider response, or private student data.
- In this 0954A stage, provider remains paused and no provider call is allowed.

## Action Event Log

`action_event_log` is a core append-only event contract. It records teacher decisions and system-visible dry-run/runtime events in normalized fields. It is not a memory store, not Feishu writeback, not scoring, and not export.

Allowed event families:

- teacher acceptance/rejection/lock/unlock
- candidate patch proposed/accepted/rejected/followed-up
- render block action clicked
- route/guard decision summary
- blocked operation with reason
- audit validation event

Forbidden event payloads include secrets, raw prompts, tokens, cookies, raw provider responses, student-private data, and hidden debug content.

## Subject Tool Binding

Subject tool binding belongs in `subject_packs/<subject>/tool_bindings` plus the core `tool_binding_registry`. Core defines the registry shape and safety gates. A subject pack declares which tools are available for which subject/stage and which output they may produce. No binding may silently call provider, memory, Feishu, scoring, export, deploy, or backend endpoints without a later explicit stage.

## Output Package Template

Output package templates split into:

- Core `output_package_model`: package envelope, artifact ids, readiness flags, teacher confirmation state, export safety, and audit metadata.
- Subject pack templates: art-specific lesson plan, student task sheet, rubric, courseware outline, public lesson package, and review package shape.

Formal export remains false in 0954A. The template contract only prepares later package modeling.

## Reuse From Existing Code

Reusable existing code and contracts:

- `index.html` script wiring shows the current integration points and short-term mount point.
- `workbench_dynamic_cards_v1.js` contains render block renderer evidence and action event append behavior.
- `workbench_agent_runtime_client_v1.js` contains runtime state, candidate, safety flag, and action log client behavior.
- `workbench_preview_viewmodel_adapter_070G.js` contains safe viewmodel normalization and dangerous gate false policy.
- `agent_output_to_existing_workbench_adapter_0952F_R1.js` preserves the 12-card legacy path and provider candidate patch presentation.
- `workbench_agent_runtime.py` contains the dry-run runtime guard, allowed/forbidden actions, state patch construction, and response safety flags.
- `workspace_block_contract_073E0.md` supplies the controlled workspace canvas direction.
- `workbench_markdown_renderer_v2_contract_070D2.md` supplies markdown-to-IR-to-safe-render-block direction.
- `provider_backed_runtime_control_contract_0952G.json` supplies provider candidate patch and event logging rules.

## Must Extract From Art Route

These must move out of core when 0954B/0954D begin:

- Art-specific identity such as "美术备课助理".
- Art-specific lesson templates and examples.
- Art-specific cards such as color rules, art classroom flow wording, resource candidates, and rubric wording.
- Art-specific prompt examples, public-lesson requirements, and material/resource bindings.
- Art-specific output package templates.

## Non-Goals

0954A does not:

- modify frontend source
- modify backend source
- create endpoints
- call providers
- read or write project memory
- write Feishu
- do formal scoring
- do formal export
- deploy servers
- seal a stage
- delete 0952F/0952G
- copy or create a new repo

## Next Stage

If this contract passes validation, the next stage is:

```text
0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY
```

0954B should create directory skeletons and placeholder README/contract files only. It should still avoid behavior rewrites until 0954C and later stages.
