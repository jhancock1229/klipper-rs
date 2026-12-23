# Map of klipper-rs

Klipper, the 3D-printer firmware, being rewritten in Rust one proven step at a time. Experimental: never run on a printer.

This product is built through the software factory. The factory's
`constitution.md` applies here in full. The role you are running as is defined
by a prompt in the factory's `agents/`. Stay inside what that role may write.

It starts as a copy of Klipper (github.com/Klipper3d/klipper) with its full
history. `master` mirrors Klipper and is never committed to. Work is on `dev`.

## Product invariants

These hold for every change to this product, on top of the constitution.

1. Nothing here runs on, flashes, or talks to a real printer or
   micro-controller. Checks run in Klipper's batch mode and in simulators only.
2. A Rust part replaces a C or Python part only when Klipper's own tests give
   the same output with either. Where the output is the command stream sent to
   a micro-controller, the same means byte for byte.
3. The license stays the GNU GPL v3 (`COPYING`). Klipper's copyright and
   license notices stay in every file that has them, and a file ported to Rust
   keeps the notice of the file it came from.
4. Nothing reaches the network at run time.

## Where things are

| Path | What it is |
| --- | --- |
| `klippy/` | The host program, in Python: `klippy.py`, `gcode.py`, `toolhead.py`, `mcu.py` and the rest |
| `klippy/chelper/` | The host's C helpers, loaded through cffi: motion queues, step timing, kinematics, the serial queue |
| `klippy/extras/`, `klippy/kinematics/` | Optional modules and the kinematics, in Python |
| `src/` | The micro-controller firmware, in C, one folder per chip family |
| `lib/` | Vendored chip libraries. Not Klipper's own code |
| `scripts/` | Tools, including `test_klippy.py` (the batch tests) and `ci-build.sh` (how Klipper's CI builds and tests) |
| `test/klippy/` | The batch tests: each `.test` names a config, a G-code file and a data dictionary |
| `test/configs/` | Firmware build configs whose data dictionaries the batch tests need |
| `config/` | Example printer configs |
| `docs/` | Klipper's documentation, plus the factory's `ARCHITECTURE.md`, `STATUS.md`, `decisions/` and `backlog.md` |
| `Makefile` | Klipper's firmware build. It must also hold the factory's contract: `ci-fast`, `ci`, `run`, `smoke` |
| `specs/NNN-slug/` | One folder per work item: `spec.md`, `plan.md`, `tasks.md`, `verdict.md`, `review.md`, `merge-facts.md`, `grade.md` |

## Working rules

- One work item is one issue and one pull request, on the branch
  `factory/NNN-slug`.
- `make ci-fast` is green before every commit.
- Tests are never deleted, skipped or loosened to get a pass.
- A decision that changes how the product is built goes in `docs/decisions/`.
  Keep this file a short map.
