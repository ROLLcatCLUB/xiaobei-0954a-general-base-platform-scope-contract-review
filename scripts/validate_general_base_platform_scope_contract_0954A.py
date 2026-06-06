from __future__ import annotations

import hashlib
import json
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGE_ID = "0954A_GENERAL_BASE_PLATFORM_SCOPE_CONTRACT"
PASS_STATUS = "GENERAL_BASE_PLATFORM_SCOPE_CONTRACT_PASS"
NEXT_STAGE = "0954B_GENERAL_BASE_PLATFORM_SKELETON_APPLY"

REQUIRED_FILES = [
    "docs/foundation/general_base_platform_scope_contract_0954A.md",
    "docs/foundation/general_base_platform_scope_contract_0954A.json",
    "docs/foundation/general_base_platform_module_boundary_0954A.json",
    "docs/foundation/general_base_platform_migration_plan_0954A.md",
    "docs/foundation/general_base_platform_directory_plan_0954A.json",
    "docs/audit/general_base_platform_scope_contract_0954A_report.md",
    "docs/audit/general_base_platform_scope_contract_0954A_result.json",
    "scripts/validate_general_base_platform_scope_contract_0954A.py",
    "docs/audit_packages/general_base_platform_scope_contract_0954A_manifest.json",
]

ZIP_PATH = "docs/audit_packages/general_base_platform_scope_contract_0954A.zip"

REQUIRED_CORE_MODULES = {
    "conversation_runtime",
    "workspace_runtime",
    "render_block_registry",
    "action_event_log",
    "candidate_patch_control",
    "teacher_confirmation_gate",
    "output_package_model",
    "subject_pack_loader",
    "tool_binding_registry",
    "audit_validation_framework",
}

REQUIRED_ART_MODULES = {
    "art_curriculum_profile",
    "art_lesson_templates",
    "art_knowledge_pack",
    "art_rubric_schema",
    "art_tool_bindings",
    "art_render_templates",
    "art_prompt_pack",
    "art_output_package_templates",
}

REQUIRED_DIRECTORY_PATHS = {
    "platform_core/",
    "platform_core/render_blocks/",
    "platform_core/action_events/",
    "platform_core/provider_candidate_control/",
    "platform_core/output_package/",
    "subject_packs/art/",
    "subject_packs/art/prompts/",
    "subject_packs/art/rubrics/",
    "subject_packs/art/tool_bindings/",
    "subject_packs/art/render_templates/",
    "compatibility/card_updates/",
    "compatibility/legacy_component_grid/",
}

MUST_BE_TRUE = {
    "render_line_paused",
    "provider_line_paused_after_0952G_R1",
    "existing_repo_reused",
    "core_modules_defined",
    "art_subject_pack_defined",
    "legacy_compatibility_defined",
    "render_blocks_direction_defined",
    "subject_pack_loader_direction_defined",
    "migration_plan_created",
    "directory_plan_created",
    "next_stage_created",
}

MUST_BE_FALSE = {
    "new_repo_created",
    "frontend_modified",
    "backend_modified",
    "endpoint_created",
    "provider_called",
    "memory_read",
    "memory_write",
    "feishu_writeback",
    "formal_scoring",
    "formal_export",
    "server_deploy",
    "seal_performed",
    "seal_allowed",
}


def read_json(relative_path: str) -> dict:
    path = ROOT / relative_path
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise AssertionError(f"{relative_path} must contain a JSON object")
    return value


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def assert_file_exists(relative_path: str) -> None:
    path = ROOT / relative_path
    if not path.is_file():
        raise AssertionError(f"missing required file: {relative_path}")


def assert_contract_flags(contract: dict) -> None:
    if contract.get("stage_id") != STAGE_ID:
        raise AssertionError("stage_id mismatch")
    if contract.get("stage_type") != "general_base_platform_scope_contract_only":
        raise AssertionError("stage_type mismatch")
    if contract.get("line_id") != "0954_GENERAL_BASE_PLATFORM":
        raise AssertionError("line_id mismatch")
    for key in MUST_BE_TRUE:
        if contract.get(key) is not True:
            raise AssertionError(f"{key} must be true")
    for key in MUST_BE_FALSE:
        if contract.get(key) is not False:
            raise AssertionError(f"{key} must be false")
    if contract.get("final_status") != PASS_STATUS:
        raise AssertionError("final_status must pass")
    if contract.get("recommended_next_stage") != NEXT_STAGE:
        raise AssertionError("recommended_next_stage mismatch")


def assert_modules(contract: dict, boundary: dict) -> None:
    if set(contract.get("core_modules") or []) != REQUIRED_CORE_MODULES:
        raise AssertionError("core_modules incomplete")
    if set(contract.get("art_subject_pack_modules") or []) != REQUIRED_ART_MODULES:
        raise AssertionError("art_subject_pack_modules incomplete")
    layers = boundary.get("layers") or {}
    if set((layers.get("platform_core") or {}).get("owns") or []) != REQUIRED_CORE_MODULES:
        raise AssertionError("platform_core boundary incomplete")
    if set((layers.get("subject_pack_art") or {}).get("owns") or []) != REQUIRED_ART_MODULES:
        raise AssertionError("subject_pack_art boundary incomplete")


def assert_directory_plan(directory_plan: dict) -> None:
    paths = {item.get("path") for item in directory_plan.get("directories") or [] if isinstance(item, dict)}
    if paths != REQUIRED_DIRECTORY_PATHS:
        missing = sorted(REQUIRED_DIRECTORY_PATHS - paths)
        extra = sorted(paths - REQUIRED_DIRECTORY_PATHS)
        raise AssertionError(f"directory plan mismatch missing={missing} extra={extra}")
    policy = directory_plan.get("creation_policy") or {}
    if policy.get("create_in_0954A") is not False:
        raise AssertionError("directory skeleton must not be created in 0954A")
    if policy.get("create_in_0954B") is not True:
        raise AssertionError("directory skeleton must be deferred to 0954B")


def assert_markdown_contains() -> None:
    contract_text = (ROOT / REQUIRED_FILES[0]).read_text(encoding="utf-8")
    migration_text = (ROOT / "docs/foundation/general_base_platform_migration_plan_0954A.md").read_text(encoding="utf-8")
    required_phrases = [
        "0952H_RENDER_LINE=PAUSED",
        "0952G_PROVIDER_LINE=PAUSED_AFTER_R1",
        "maps to `legacy_card_block`",
        "0952F 12-card experience continues to run",
        "0952G provider candidate patch maps to `candidate_patch_block`",
        "provider remains paused",
        "formal export remains false",
    ]
    contract_text_lower = contract_text.lower()
    for phrase in required_phrases:
        if phrase.lower() not in contract_text_lower:
            raise AssertionError(f"contract markdown missing phrase: {phrase}")
    for stage in [
        "0954A",
        "0954B",
        "0954C",
        "0954D",
        "0954E",
        "0954F",
        "0954G",
    ]:
        if stage not in migration_text:
            raise AssertionError(f"migration plan missing stage: {stage}")


def assert_manifest() -> None:
    manifest = read_json("docs/audit_packages/general_base_platform_scope_contract_0954A_manifest.json")
    if manifest.get("stage_id") != STAGE_ID:
        raise AssertionError("manifest stage_id mismatch")
    if manifest.get("package_type") != "github_review_audit_package":
        raise AssertionError("manifest package_type mismatch")
    files = manifest.get("files") or []
    paths = {item.get("path") for item in files if isinstance(item, dict)}
    expected = set(REQUIRED_FILES)
    if paths != expected:
        raise AssertionError(f"manifest paths mismatch: {sorted(expected - paths)}")
    for item in files:
        rel = item.get("path")
        if rel == "docs/audit_packages/general_base_platform_scope_contract_0954A_manifest.json":
            if item.get("sha256") != "SELF_REFERENTIAL_MANIFEST":
                raise AssertionError("manifest self entry must be SELF_REFERENTIAL_MANIFEST")
            continue
        actual = sha256_file(ROOT / rel)
        if item.get("sha256") != actual:
            raise AssertionError(f"manifest sha256 mismatch: {rel}")


def assert_zip() -> None:
    zip_file = ROOT / ZIP_PATH
    if not zip_file.is_file():
        raise AssertionError("zip package missing")
    with zipfile.ZipFile(zip_file, "r") as zf:
        names = set(zf.namelist())
    expected = set(REQUIRED_FILES)
    if names != expected:
        raise AssertionError(f"zip entries mismatch missing={sorted(expected - names)} extra={sorted(names - expected)}")


def main() -> int:
    for relative_path in REQUIRED_FILES:
        assert_file_exists(relative_path)
    contract = read_json("docs/foundation/general_base_platform_scope_contract_0954A.json")
    result = read_json("docs/audit/general_base_platform_scope_contract_0954A_result.json")
    boundary = read_json("docs/foundation/general_base_platform_module_boundary_0954A.json")
    directory_plan = read_json("docs/foundation/general_base_platform_directory_plan_0954A.json")
    assert_contract_flags(contract)
    assert_contract_flags(result)
    assert_modules(contract, boundary)
    assert_directory_plan(directory_plan)
    assert_markdown_contains()
    assert_manifest()
    assert_zip()
    print("ALL_0954A_GENERAL_BASE_PLATFORM_SCOPE_CONTRACT_CHECKS_OK")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"0954A_VALIDATION_FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
