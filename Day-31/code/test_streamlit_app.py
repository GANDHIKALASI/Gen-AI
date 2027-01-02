"""
Day 31: Streamlit Prompt Playground Verification Script
Verifies:
1. Required Streamlit widget calls in app.py via AST inspection
2. Pure-Python build_prompt_response() behavior (valid & empty-prompt validation)
3. Streamlit AppTest end-to-end simulation if streamlit is installed
"""

import ast
import json
from pathlib import Path

from app import AVAILABLE_MODELS, build_prompt_response

REQUIRED_WIDGETS = {
    "set_page_config",
    "title",
    "caption",
    "sidebar",
    "selectbox",
    "slider",
    "number_input",
    "text_input",
    "text_area",
    "button",
    "warning",
    "success",
    "json",
}


def check_ast_widgets(app_path: Path) -> list[str]:
    tree = ast.parse(app_path.read_text(encoding="utf-8"))
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id == "st":
                found.add(node.attr)
    missing = sorted(REQUIRED_WIDGETS - found)
    assert not missing, f"Missing expected Streamlit calls: {missing}"
    return sorted(found)


def main() -> None:
    print("=== Day 31 Streamlit App Verification ===\n")

    app_path = Path(__file__).resolve().parent / "app.py"
    found_widgets = check_ast_widgets(app_path)
    print(f"1) AST widget check PASSED ({len(found_widgets)} Streamlit APIs verified):")
    print("   " + ", ".join(found_widgets))

    # 2. Valid prompt response builder
    res = build_prompt_response(
        model=AVAILABLE_MODELS[0],
        system_role="GenAI Tutor",
        user_prompt="Explain Streamlit rerun behavior in one line.",
        temperature=0.3,
        max_tokens=512,
    )
    assert res["model"] == "gpt-4o-mini"
    assert res["temperature"] == 0.3
    assert res["max_tokens"] == 512
    print("\n2) build_prompt_response() valid input PASSED:")
    print(json.dumps(res, indent=2))

    # 3. Empty prompt guard
    try:
        build_prompt_response(
            model=AVAILABLE_MODELS[1],
            system_role="",
            user_prompt="   ",
            temperature=0.5,
            max_tokens=256,
        )
        raise AssertionError("Expected ValueError for empty prompt")
    except ValueError as exc:
        print(f"\n3) Empty prompt validation PASSED: {exc}")

    # 4. Optional Streamlit AppTest if installed
    try:
        from streamlit.testing.v1 import AppTest  # type: ignore

        at = AppTest.from_file(str(app_path)).run()
        at.text_area[0].input("Hello Streamlit!").run()
        at.button[0].click().run()
        assert len(at.success) == 1
        print("\n4) Streamlit AppTest UI simulation PASSED!")
    except ImportError:
        print("\n4) Streamlit AppTest skipped (streamlit not installed in system python3).")

    print("\n[PASS] All Day 31 Streamlit component & logic checks passed!")


if __name__ == "__main__":
    main()
