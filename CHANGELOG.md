# Release notes

## 2.7.3

- The missing-item alert now checks the current slot and role before saved scans. Sneaky Git Grab's Hacker requires Tunneling Virus (#71).
- If the required item cannot be identified, the alert says "Check role in Torn" instead of guessing from nearby text.

## 2.7.2

- Release the OC card rendering and Tunneling Virus warning fixes from the revised 2.7.1 package.
- Update userscript metadata and the internal suite version to 2.7.2; retain existing settings, features and storage keys.

## 2.7.1

- Detect OC cards and role slots without depending on hashed wrapper names or fixed nesting. Restore missing role indicators on page updates, including numbered roles.
- Show an unavailable message when role weights are incomplete; suppress partial team estimates and deduplicate weight requests.

- Correct the OC warning name for item 71 to Tunneling Virus (Sneaky Git Grab, Hacker). The item ID was already correct; the warning previously said Armored Virus.

- Release the PDA smart-quote parsing fix and personal status-icon placement fix previously supplied in the corrected 2.7.0 package.
- Updated userscript metadata and the internal suite version to 2.7.1. All existing features and fixes are retained.

## 2.7.0

- Escape smart quote characters in source to prevent Torn PDA quote normalization from breaking parsing (Unexpected identifier s). Displayed text is preserved.

- Restrict personal status icons to the sidebar/topbar trays; prevent Blood Bag Reminder and Target Intelligence from mounting on employee rows. Medical Advisor and Prayer Reminder now use the same scoped lookup. Remove stale misplaced icons when the tray is checked.

- Updated the userscript and internal suite version to 2.7.0.
- Includes the cumulative 2.6.5.3 features and fixes, including restored settings-icon placement controls.

## 2.6.5.3 — cumulative build

- Restored General → Settings icon controls: sidebar, chat controls, status-icon tray, floating button and hide all. Preferences persist after reload and are respected by launcher repair on PC/PDA. Floating buttons support all four corners and the suite accent colour.

- Added Earn Your Stripes to OC item mappings and Item Intel: Picklock/Lockpicks 1203, Muscle/Cattle Prod 1257, Cat Burglar/Festering Chicken 876 (consumed), Hunter/Blowgun 244.
- Show pending role weights until the upstream dataset contains all four roles; do not invent equal weights or a weighted success estimate.
- Retain the Legacy sidebar settings placement fix, Training Planner visibility improvements, live training counter fixes and company activity-log isolation from recent builds.

## GitHub migration preparation

- Formatted the retained development source without minification or variable renaming.
- Added repository-specific release metadata generation and migration instructions.
- Preserved script identity, storage keys, features and version 2.6.5.3.
- Repository publication and live update tests are pending.
