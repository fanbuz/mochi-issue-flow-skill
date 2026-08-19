import sys
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from validate_issue_body import validate


VALID_CAPABILITY = """# Capability: Example

## Goal

Deliver a stable example.

## Parent or tracking carrier

https://example.com/owner/repo/issues/1

## Implementation checklist

- [ ] Add the supported capability.

## Dependencies checklist

- [ ] [Upstream issue](https://example.com/owner/other/issues/2) supplies the required API.

## Verification checklist

- [ ] Repeating the request yields the same observable result.
"""


VALID_MIGRATION = """# Migration: v1 to v2

## Purpose

Move the current state safely.

## Implementation checklist

- [ ] Freeze the source snapshot.

## Dependencies checklist

- [ ] The source owner approves the cutover window.

## Verification checklist

- [ ] Existing links resolve to the canonical target.

## Closeout checklist

- [ ] Migration evidence is recorded on the canonical carrier.
"""


class IssueBodyValidationTest(unittest.TestCase):
    def test_accepts_capability_body_with_parent_url(self):
        self.assertEqual(
            [],
            validate(
                VALID_CAPABILITY,
                "capability",
                "https://example.com/owner/repo/issues/1",
            ),
        )

    def test_accepts_standalone_l1_capability_body(self):
        body = VALID_CAPABILITY.replace("https://example.com/owner/repo/issues/1", "not applicable")

        self.assertEqual([], validate(body, "capability"))

    def test_migration_requires_closeout_checklist(self):
        body = VALID_MIGRATION.replace("## Closeout checklist\n\n- [ ] Migration evidence is recorded on the canonical carrier.\n", "")

        self.assertIn("missing required section: Closeout checklist", validate(body, "migration"))

    def test_rejects_plain_bullet_in_checklist_section(self):
        body = VALID_CAPABILITY.replace(
            "- [ ] Add the supported capability.",
            "- Add the supported capability.",
        )

        self.assertIn(
            "section has no checkbox: Implementation checklist",
            validate(body, "capability"),
        )
        self.assertIn(
            "plain bullet in checklist section Implementation checklist: - Add the supported capability.",
            validate(body, "capability"),
        )

    def test_rejects_checked_item_without_evidence_override(self):
        body = VALID_CAPABILITY.replace("- [ ] Add the supported capability.", "- [x] Add the supported capability.")

        self.assertIn(
            "checked item requires --allow-checked: - [x] Add the supported capability.",
            validate(body, "capability"),
        )
        self.assertEqual([], validate(body, "capability", allow_checked=True))

    def test_rejects_short_dependency_reference(self):
        body = VALID_CAPABILITY.replace(
            "[Upstream issue](https://example.com/owner/other/issues/2)",
            "Upstream issue #2",
        )

        self.assertIn(
            "dependency carrier must use a full URL: - [ ] Upstream issue #2 supplies the required API.",
            validate(body, "capability"),
        )


if __name__ == "__main__":
    unittest.main()
