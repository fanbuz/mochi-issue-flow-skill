import sys
import unittest
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from validate_issue_body import validate


VALID_CAPABILITY = """# 能力：示例

## 目标

交付稳定的示例能力。

## 父任务或跟踪载体

https://example.com/owner/repo/issues/1

## 实施 checklist

- [ ] 增加受支持的能力。

## 依赖 checklist

- [ ] [上游 issue](https://example.com/owner/other/issues/2) 提供所需接口。

## 验证 checklist

- [ ] 重复请求得到相同的可观察结果。
"""


VALID_MIGRATION = """# 迁移：v1 至 v2

## 目的

安全迁移当前状态。

## 实施 checklist

- [ ] 冻结源端快照。

## 依赖 checklist

- [ ] 源端责任方批准切换窗口。

## 验证 checklist

- [ ] 既有链接解析到权威目标。

## 关单 checklist

- [ ] 迁移证据已记录在权威载体。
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
        body = VALID_CAPABILITY.replace("https://example.com/owner/repo/issues/1", "不适用")

        self.assertEqual([], validate(body, "capability"))

    def test_migration_requires_closeout_checklist(self):
        body = VALID_MIGRATION.replace("## 关单 checklist\n\n- [ ] 迁移证据已记录在权威载体。\n", "")

        self.assertIn("缺少必需章节：关单 checklist", validate(body, "migration"))

    def test_rejects_plain_bullet_in_checklist_section(self):
        body = VALID_CAPABILITY.replace(
            "- [ ] 增加受支持的能力。",
            "- 增加受支持的能力。",
        )

        self.assertIn(
            "章节中没有 checkbox：实施 checklist",
            validate(body, "capability"),
        )
        self.assertIn(
            "checklist 章节中存在普通项目符号 实施 checklist：- 增加受支持的能力。",
            validate(body, "capability"),
        )

    def test_rejects_checked_item_without_evidence_override(self):
        body = VALID_CAPABILITY.replace("- [ ] 增加受支持的能力。", "- [x] 增加受支持的能力。")

        self.assertIn(
            "已勾选项需要 --allow-checked：- [x] 增加受支持的能力。",
            validate(body, "capability"),
        )
        self.assertEqual([], validate(body, "capability", allow_checked=True))

    def test_rejects_short_dependency_reference(self):
        body = VALID_CAPABILITY.replace(
            "[上游 issue](https://example.com/owner/other/issues/2)",
            "上游 issue #2",
        )

        self.assertIn(
            "依赖载体必须使用完整 URL：- [ ] 上游 issue #2 提供所需接口。",
            validate(body, "capability"),
        )


if __name__ == "__main__":
    unittest.main()
