# Train: the plan's record

The plan of the Spider-Bot's new gear train, approved on 2026-12-28. **The parts live in [`cad/robot`](../robot/)**
(`drive.py`, checked by `drive_verify.py`); nothing here is printed.

| File | What it is |
|---|---|
| `spec.json`, `plan.json`, `design-plan.md` | The request, the plan and the plan as tables |
| `layout3d.py` | The plan's solids at their true size and place |
| `probes/` | The studies behind the numbers: teeth, wedging, paths, strength, the train in MuJoCo |
| `old_drive.py` | The train printed before this one, frozen: the plan, the printed coupons and the probes' control read it |
