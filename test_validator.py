from validator import validate_code_patch


def test_valid_patch_with_tests_passes():
    result = validate_code_patch(
        modified_files=["src/billing/invoice.py", "tests/test_invoice.py"],
        test_results={"test_zero_amount": True, "test_negative_discount": True},
    )
    assert result.passed is True
    assert result.errors == []
    assert result.warnings == []


def test_empty_patch_fails():
    result = validate_code_patch(modified_files=[], test_results={})
    assert result.passed is False
    assert "No modified files found in patch." in result.errors


def test_missing_test_file_adds_warning():
    result = validate_code_patch(
        modified_files=["src/billing/invoice.py"],
        test_results={"test_zero_amount": True},
    )
    assert result.passed is True
    assert len(result.warnings) == 1


def test_failing_unit_test_blocks_patch():
    result = validate_code_patch(
        modified_files=["src/billing/invoice.py", "tests/test_invoice.py"],
        test_results={"test_zero_amount": False},
    )
    assert result.passed is False
    assert "test_zero_amount" in result.errors[0]
