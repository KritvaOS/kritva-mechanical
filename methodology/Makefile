# Convenience targets for the methodology workflow (task ROB-MECH-056).
#
# Run from the repository root:  make -C methodology help
# These are NOT the program's standard gates: the root Makefile is owner-controlled
# (AGENTS.md) and wiring validate.sh into its gates is an open owner question
# (methodology/README.md section 8, question 7). Nothing here changes the root targets.
#
# Recipes start with ">" like the root Makefile (.RECIPEPREFIX). Requires GNU make 3.82+.
# Environment passed through: RUN_ID (results folder name, default "latest") and
# METHODOLOGY_VENV (alternative virtual environment, used for tool-upgrade rehearsals).

.RECIPEPREFIX = >

.PHONY: help setup fetch run validate all

help:
> @echo "Methodology workflow (third-party models only; see methodology/README.md):"
> @echo "  make -C methodology setup      venv, pinned packages, tool version check (no sudo)"
> @echo "  make -C methodology fetch      download pinned models, verify SHA-256 (network)"
> @echo "  make -C methodology run        CAD checks plus static and modal cases (about 10 min, fetches models first)"
> @echo "  make -C methodology validate   checks and baseline comparison (exit 0 only if all pass)"
> @echo "  make -C methodology all        setup, run, validate in order"
> @echo "Apt packages (calculix-ccx and libraries) must be installed first; see the README."

setup:
> bash workflows/setup.sh

fetch:
> bash workflows/fetch_models.sh

run:
> bash workflows/run_all.sh

validate:
> bash workflows/validate.sh

all: setup run validate
