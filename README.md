# Multi-Framework Control Crosswalk (`controls_matrix`)

[![Validate Multi-Framework Control Crosswalk](https://github.com/Tsukneeahh/multi-framework-control-crosswalk/actions/workflows/validate-crosswalk.yml/badge.svg)](https://github.com/Tsukneeahh/multi-framework-control-crosswalk/actions/workflows/validate-crosswalk.yml)

**A machine-readable GRC control library and Python CLI engine implementing a "Test Once, Comply Many" architecture across SOC 2, PCI DSS v4.0.1, NIST 800-53 Rev 5, and ISO 27001:2022.**

---

### Problem Statement
Scaling SaaS and fintech engineering teams frequently suffer from "audit fatigue" when maintaining separate, manually updated spreadsheets for each regulatory framework. Duplicate evidence requests slow down engineering sprints, while unversioned spreadsheets create drift between documented policies and actual technical controls.

### Architectural Solution
1. **Single Source of Truth (`controls_matrix.yaml`):** Defines internal unified controls (`CTRL-*`) in Git-versioned YAML, mapping each technical control to multiple regulatory citations, automated vs. hybrid test types, and concrete cloud/tool evidence sources.
2. **Automated Readiness & Gap CLI (`gap_analyzer.py`):** Parses the YAML matrix using `yaml.safe_load()`, filters controls by target framework or maturity status (`implemented`, `partial`, `gap`), and generates scannable Markdown audit-readiness checklists.
3. **Continuous Validation (`.github/workflows/validate-crosswalk.yml`):** Executes automated schema and report validation on every commit via GitHub Actions.

---

### Quick Start & Usage

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate a full PCI DSS v4.0.1 readiness checklist
python gap_analyzer.py --framework pci_dss_4

# 3. Isolate only unimplemented gaps for SOC 2
python gap_analyzer.py --framework soc2 --status gap

# 4. Export a readiness report directly to a Markdown file
python gap_analyzer.py --framework nist_800_53 --output nist_readiness.md