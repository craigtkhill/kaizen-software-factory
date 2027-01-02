import importlib.util
from pathlib import Path

SKILLS = Path("skills")
WORKFLOWS = SKILLS / "workflows"

spec = importlib.util.spec_from_file_location("create_diagram", Path(__file__).parent / "create_diagram.py")
create_diagram = importlib.util.module_from_spec(spec)
spec.loader.exec_module(create_diagram)

diagrams = {path: create_diagram.build(path) for path in create_diagram.workflows(WORKFLOWS)}
in_diagrams = {node.label for diagram in diagrams.values() for node in diagram.nodes if not node.diamond and not node.terminal}
skills = {path.parent.name for path in SKILLS.glob("*/SKILL.md")}

failed = False
for name in sorted(skills - in_diagrams):
    print(f"FAIL {name}: skill is not in a workflow diagram")
    failed = True
for name in sorted(in_diagrams - skills):
    print(f"FAIL {name}: workflow calls a skill that does not exist")
    failed = True
for path, diagram in diagrams.items():
    svg = path.with_suffix(".svg")
    if not svg.exists() or svg.read_text() != diagram.svg():
        print(f"FAIL {svg}: out of date, run create_diagram.py on {WORKFLOWS}")
        failed = True
    if not Path("commands", f"{path.stem}.md").exists() and path.stem != "skill":
        print(f"FAIL {path}: workflow has no command")
        failed = True

raise SystemExit(failed)
