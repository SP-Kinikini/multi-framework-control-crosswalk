import argparse
import sys
from pathlib import Path
import yaml


def load_controls(matrix_path: Path) -> dict:
    """Load and parse the unified YAML control matrix."""
    if not matrix_path.exists():
        print(f"Error: Control matrix not found at {matrix_path}", file=sys.stderr)
        sys.exit(1)

    with matrix_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def filter_by_framework(controls: list, framework: str, status_filter: str = "all") -> list:
    """Filter controls mapped to a target framework and optional implementation status."""
    matched = []
    for ctrl in controls:
        mappings = ctrl.get("mappings", {})
        if framework not in mappings or not mappings[framework]:
            continue

        status = ctrl.get("implementation_status", "unknown").lower()
        if status_filter != "all" and status != status_filter.lower():
            continue

        matched.append(ctrl)
    return matched


def generate_markdown_report(controls: list, framework: str, status_filter: str) -> str:
    """Format filtered controls into a scannable audit-readiness Markdown checklist."""
    total = len(controls)
    implemented = sum(1 for c in controls if c.get("implementation_status") == "implemented")
    partial = sum(1 for c in controls if c.get("implementation_status") == "partial")
    gaps = sum(1 for c in controls if c.get("implementation_status") == "gap")

    lines = [
        f"# Audit Readiness & Gap Report: `{framework.upper()}`",
        f"- **Filter Applied:** `{status_filter}`",
        f"- **Total Mapped Controls:** {total} ({implemented} Implemented | {partial} Partial | {gaps} Gap)",
        "",
        "| Control ID | Domain | Title | Framework Refs | Test Type | Status |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for ctrl in controls:
        refs = ", ".join(ctrl["mappings"].get(framework, []))
        status = ctrl.get("implementation_status", "unknown").upper()
        checkbox = "[x]" if status == "IMPLEMENTED" else "[ ]"
        lines.append(
            f"| {checkbox} **{ctrl['control_id']}** | {ctrl['domain']} | {ctrl['title']} | `{refs}` | {ctrl['test_type']} | **{status}** |"
        )

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Query the unified GRC control crosswalk and generate framework gap checklists."
    )
    parser.add_argument(
        "--framework",
        required=True,
        choices=["soc2", "pci_dss_4", "nist_800_53", "iso_27001"],
        help="Target compliance framework to evaluate.",
    )
    parser.add_argument(
        "--status",
        default="all",
        choices=["all", "implemented", "partial", "gap"],
        help="Filter by implementation status (default: all).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional file path to save the generated Markdown report.",
    )
    args = parser.parse_args()

    matrix_file = Path(__file__).parent / "controls_matrix.yaml"
    data = load_controls(matrix_file)
    controls = data.get("controls", [])

    filtered = filter_by_framework(controls, args.framework, args.status)
    report = generate_markdown_report(filtered, args.framework, args.status)

    print(report)

    if args.output:
        args.output.write_text(report + "\n", encoding="utf-8")
        print(f"\nReport saved to {args.output}")


if __name__ == "__main__":
    main()