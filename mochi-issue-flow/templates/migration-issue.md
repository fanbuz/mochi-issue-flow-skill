# Migration: {from protocol/version} to {to protocol/version}

## Purpose

{What changes and the compatibility outcome}

## Migration scope

- Source carriers/artifacts: {list}
- Canonical target: {new carrier or Flow Card}
- Compatibility window: {dates or release versions}
- Parent or tracking carrier: {full URL or `not applicable`}

## Implementation checklist

- [ ] Freeze the source current-state snapshot.
- [ ] Create and validate the target state.
- [ ] Add bidirectional links and migration evidence.
- [ ] Move active ownership after acceptance.
- [ ] Retain the source as an archived pointer; do not leave two authorities.

## Dependencies checklist

- [ ] {source owner, access, approval, or compatibility condition needed to begin}

## Verification checklist

- [ ] One carrier/comment is authoritative after cutover.
- [ ] Registry state is bound to the canonical revision, or has an approved waiver.
- [ ] Existing links resolve to the new current-state record.
- [ ] Rollback owner and condition are recorded.

## Closeout checklist

- [ ] Migration evidence is recorded on the canonical carrier.
- [ ] Linked carriers have their current outcome and next owner recorded.
- [ ] The closeout audit passes, or an approved exception is recorded.
