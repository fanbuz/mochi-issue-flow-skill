# Mochi Issue Flow Templates

These templates are intentionally carrier-neutral. Replace "issue" with ticket, task, request, card, or another durable workflow carrier when needed.

For V3 staged multi-repository work, use `../templates/flow-card-comment.md` as the one canonical current-state record; use `../templates/capability-issue.md`, `../templates/migration-issue.md`, `../templates/evidence-comment.md`, and `../templates/delivery-packet.json` for supporting artifacts.

## 可执行 Issue 约定

Issue 正文默认使用中文；除非用户明确要求，否则不生成双语或英文正文。实施工作使用 `../templates/capability-issue.md`，协议或载体迁移使用 `../templates/migration-issue.md`。能力 issue 必须包含以下章节，且每个章节至少有一个 checkbox：

```md
## 实施 checklist

- [ ] 可交付的实施动作

## 依赖 checklist

- [ ] 前置条件及其解除条件

## 验证 checklist

- [ ] 可观察、可复现的结果
```

迁移 issue 还必须包含至少一个 checkbox 的 `## 关单 checklist`。目标、范围、稳定设计规则、字段定义、非目标和风险使用普通陈述或普通列表；不得在 checklist 章节中使用普通项目符号代替可追踪动作。

新建 issue 正文默认使用 `- [ ]`。只有存在已关联或已记录的实施、运行、数据或明确审批证据时，才使用 `- [x]`。验证项描述结果，而不是“完成开发”这类过程活动。跨仓依赖使用完整载体 URL，并说明所需能力或解除条件；不能只写 `#123`。

关联子载体应在正文中记录父任务或跟踪载体 URL；没有父任务的 L1 载体可以填写“不适用”。创建或更新载体前，以及回读已保存正文后，均需校验：

```bash
python3 scripts/validate_issue_body.py --type capability ISSUE_BODY.md
python3 scripts/validate_issue_body.py --type migration ISSUE_BODY.md
```

关联子载体还应传入已知父任务 URL：

```bash
python3 scripts/validate_issue_body.py --type capability --parent-url PARENT_URL ISSUE_BODY.md
```

校验失败即代表载体写入结果不成立。修复后重新校验；在校验通过前，不得汇报 issue 已创建或已更新。

## Recognition Card

```md
## Detected workflow action
- Action:
- Reason:
- Route: single-repo / linked issue / staged multi-repo flow / read-only
- This will create:
- Needs confirmation:
```

## Current-State Card

```md
## Current work state
- Task:
- Type:
- Current state:
- Current owner:
- Next action:
- Blocker:
- Source:
```

## Linked Issue Confirmation

```md
## Confirm linked issue creation
- Source issue:
- Target repository/team:
- Collaboration type:
- Current goal:
- Support scope:
- Acceptance criteria:
- Will update:
  - create target issue
  - add backlink to source issue
  - record registry/index entry if used
  - generate handoff package
```

## Tracking Issue Current-State Block

```md
## Flow state
- flowId:
- flow owner:
- flow state: planned / active / gate-blocked / done / suspended
- current phase:
- active contracts:
- next action owner:
- next action:
- active linked issues:
- blockers:
- last state update:
```

## Contract Entry

```md
## Contract {contractId}
- state: draft / agreed / implemented / verified
- owner:
- participants:
- scope:
- acceptance:
- affected linked issues:
- last state update:
```

Rule: not agreed, no implementation. Contract changes update the tracking issue first, then affected linked issues.

## Phase Gate Block

```md
## Phase {phase}
- state: planned / active / gate-blocked / done / suspended
- entryCriteria:
- exitCriteria:
- rollback:
- required linked issues:
- gate result:
- next phase:
- last state update:
```

Exit must pass before downstream linked issues are opened. At phase close, required linked issues must be terminal or explicitly suspended.

## Linked Issue Current-State Block

```md
## Linked work state
- linkId:
- source issue:
- target issue:
- role: driver / support
- state: needs-support / support-in-progress / support-ready / driver-verifying / driver-feedback / done / suspended
- current owner:
- next action owner:
- next action:
- acceptance criteria:
- upstream comment:
- suspended reason:
- recovery condition:
- last state update:
```

`suspended reason` and `recovery condition` are required when state is `suspended`.

## Handoff Package

```md
## Handoff package
- To:
- Role:
- Goal:
- Source issue:
- Current state:
- Expected output:
- Acceptance criteria:
- Important links:
- Please do not:

Prompt:
You are joining an issue-driven workflow as the {role}. Read the source and target carriers, trust their current-state blocks, complete the next action, and write a concise current-state update with evidence and owner.
```

## Closeout Card

```md
## Closeout check
- Delivery committed/published:
- Verification completed:
- Linked issues updated:
- Driver/acceptance owner approved:
- Registry/cache consistent:
- Remaining risks:
- Can close:
```
