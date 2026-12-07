# Baseline pilot: localized image editing without segmentation

Exploratory baseline-only pilot for 13 selected PIE-Bench images. This records unintended changes when an image editor has no segmentation or region-selection tool. The curated sample spans localized color, object replacement, addition, removal, attribute/content, pose, and material edits; it is purposive, not random or representative. Selected originals and prompts are in `cases.csv` and `images/`; see `selection_notes.md`. It does not run a model: this Harbor project has software-engineering tasks, no image-editing adapter. Run edits in your image editor, then use this CSV workflow.

## Prepare cases

Use the provided `cases.csv` and 13 images. Keep originals unchanged and save each output separately.

If you use an evaluation-only ROI, inspect each image and fill all four normalized coordinates in `cases.csv` before editing. Coordinates run from top-left (0,0) to bottom-right (1,1). Do not show the ROI to the agent or use it for editing. It is only a human scoring aid, not a segmentation mask. Coordinates are left blank rather than guessed; all four may remain blank if you use side-by-side visual review without ROI-based evaluation.

## Run the baseline

Use the same agent, model, tool, settings, and prompt style for all cases. Disable segmentation, masks, selections, and other region isolation. Save outputs separately; do not repair them. Optional repeated runs are attempts, not new independent images.

The Harbor adapter invokes coding agents in workspaces; it cannot accept image inputs or call an image editor. make agent is not the way to run this pilot unless you add an image-capable agent and adapter.

## Score and summarize

From the repository root, prepare a score sheet:

python experiments/image_editing_baseline/pilot.py prepare --manifest experiments/image_editing_baseline/cases.csv --out experiments/image_editing_baseline/scores.csv

Fill output_path; edit_success (1 failed to 5 fully correct); collateral_changes (yes/no); collateral_severity (1 none to 5 major; use 1 when no collateral changes); optionally reviewer_id and notes. Add a row per repeat and change run_id. Review each original and output side by side and note examples. A reviewer may be kept unaware of the hypothesis; baseline-only cannot blind condition.

Summarize after ratings are complete:

python experiments/image_editing_baseline/pilot.py summarize --manifest experiments/image_editing_baseline/cases.csv --scores experiments/image_editing_baseline/scores.csv

The report gives unique images, attempts, mean edit-success rating, collateral-change rate, and mean severity. Visual review is primary; pixel differences can be misleading after compression, resampling, or generative texture changes. Report examples and counts with averages. Treat 10–15 cases as exploratory for this setup, not a general estimate or evidence segmentation helps. A later segmentation comparison should reuse images, prompts, settings, and run plan, then compare paired case results.
