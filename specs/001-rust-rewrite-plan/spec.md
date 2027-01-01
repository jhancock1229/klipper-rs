# 001-rust-rewrite-plan: Plan the Klipper rewrite in Rust

Issue: #1

## Problem
The owner has no ordered path from upstream Klipper to a Rust replacement with equivalent behavior. The factory also lacks local checks that distinguish verified work from checks blocked by missing tools.

## Who it is for
The owner sequencing pull requests in the factory and contributors checking each change against Klipper on this machine.

## Acceptance criteria
AC1. The owner can trace every Klipper component in the Python host (including extras and kinematics), C helpers, and firmware (shared code and every supported chip family) to planned Rust work.
AC2. The factory view shows the same ordered items as docs/backlog.md, with one row per item under Order, Item, Title, After, Proven by, Size and Issue in that order. Issue is blank until a corresponding issue exists.
AC3. Each item identifies one independently reviewable pull request with a bounded outcome, a rough size on an explained scale and either no prerequisites or references to earlier items.
AC4. Each item names a check and observable pass condition. Before replacement, Klipper’s own tests must produce matching output with the original and Rust versions, including byte-for-byte identical MCU command streams.
AC5. The owner can identify the first work requiring each missing prerequisite, including avr-gcc and scripts/klippy-requirements.txt, and which checks can run with cc, arm-none-eabi-gcc, cargo, rustc and Python 3.14 today. Installation stays with the owner.
AC6. The Makefile provides ci-fast for quick pre-commit checks, ci for broader verification, run for a local exercise and smoke for a minimal observable result. Each performs meaningful available work, reports its scope and propagates failures. Missing prerequisites are identified and blocked checks never count as passes. `make ci` runs the checks this machine has the tools for, exits 0 when they pass, and lists the rest as blocked, not passed. `make ci-full` runs everything and fails on any block. Existing tests remain intact and required.
AC7. All planned and current runtime exercises stay offline and use only batch mode or simulation. Nothing contacts, flashes or executes on physical printers or micro-controllers.
AC8. The change leaves master, GPL v3 COPYING and all existing copyright and license notices intact. The plan requires each future Rust port to retain its source notices.

## Non-goals
No Rust implementation, port, dependency installation, issue creation or hardware validation. Rewriting vendored chip libraries is outside the Klipper scope.

## Open questions
None.
