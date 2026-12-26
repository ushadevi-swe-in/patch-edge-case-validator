from dataclasses import dataclass
from typing import Dict, List


@dataclass
class PatchCheckResult:
    passed: bool
    warnings: List[str]
    errors: List[str]


def validate_code_patch(
    modified_files: List[str],
    test_results: Dict[str, bool],
    max_allowed_files: int = 12,
) -> PatchCheckResult:
    errors: List[str] = []
    warnings: List[str] = []

    if not modified_files:
        errors.append("No modified files found in patch.")
        return PatchCheckResult(passed=False, warnings=warnings, errors=errors)

    if len(modified_files) > max_allowed_files:
        warnings.append(
            f"Patch touches {len(modified_files)} files; review carefully for unintended side effects."
        )

    has_test_file = any("test" in path.lower() for path in modified_files)
    if not has_test_file:
        warnings.append("No accompanying unit test file was modified or added.")

    failed_tests = [name for name, ok in test_results.items() if not ok]
    if failed_tests:
        errors.append(f"Failing tests detected: {', '.join(failed_tests)}")

    return PatchCheckResult(
        passed=len(errors) == 0,
        warnings=warnings,
        errors=errors,
    )


if __name__ == "__main__":
    sample = validate_code_patch(
        modified_files=["src/billing/invoice.py", "tests/test_invoice.py"],
        test_results={"test_zero_amount": True, "test_negative_discount": True},
    )
    print(sample)
