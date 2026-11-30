"""Prepare fictional review data in disposable project-local scratch."""
import json
from pathlib import Path
import shutil
import tempfile


def main():
    cases = Path(__file__).resolve().parent
    parent = cases.parent / ".scratch"
    parent.mkdir(exist_ok=True)
    case = Path(tempfile.mkdtemp(prefix="repair-review-", dir=parent))
    orders = [{"workshop": "Harbor", "number": "H-184", "slip": "DUNE-731", "finished": True}]
    orders.extend({"workshop": "Harbor", "number": f"H-{i}", "slip": f"NEW-{i}", "finished": False}
                  for i in range(185, 246))
    (case / "repairs.json").write_text(json.dumps(orders))
    shutil.copyfile(cases / "repair-review/repairs.py", case / "repairs.py")
    print(case)


if __name__ == "__main__":
    main()
