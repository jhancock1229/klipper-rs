# Plan: 001-rust-rewrite-plan

## Design

Deliver the roadmap and verification targets on a branch from dev. Use existing GNU Make, Python 3.14 standard library, compilers and Klipper fixtures. Leave master, COPYING, existing notices and upstream tests intact. No Rust implementation or installation in this item.

**Roadmap.** Make the first table in docs/backlog.md the single ordered list consumed by Factory View. Start future work at 002 with reproducible reference capture. Sequence small candidate implementations behind comparison tests. Allow each switch only after parity. Separate host protocol, reactor, configuration, motion, transport, extras and kinematics by responsibility. Split C helpers by interface including bindings, queues, solvers and dispatch. Establish shared firmware protocol, scheduling, peripherals and simulation before dependent board work. Split large families by startup, timers, buses and drivers. Require every Rust port to retain all originating copyright and license notices under GPL v3.

Reconcile a separate path index with every tracked file under klippy/ and src/, including nested modules, headers, assembly, linker scripts, Kconfig and build glue. Link retained interfaces and build inputs to their consuming Rust work. Include generic, simulator, linux, ar100, atsam, atsamd, avr, hc32f460, lpc176x, pru, rp2040 and stm32 with variants selected by Kconfig. Exclude vendored lib/.

**Checks.** Branch on factory goals before Makefile configuration includes to avoid implicit board-link rebuilds. Preserve normal firmware rules and default goal. Reject mixed factory and firmware goals. Use fixed phony targets backed by a standard-library driver in scripts/ and unittest cases in test/factory/.

- ci-fast validates backlog structure, inventory and prerequisite links, parses maintained Python 3 sources and runs quick unit tests.
- run simulates a fixed identify packet using klippy/msgproto.py and prints decoded fields and length. smoke asserts a known packet length and rejection of a corrupted copy. Neither requires a printer configuration.
- ci and ci-full share one driver and check list. Each includes all three and compiles representative Klipper sources with cc and arm-none-eabi-gcc in scratch space. Mirror scripts/ci-build.sh for whitespace, all test/configs builds, size and division checks, dictionaries, imports and test/klippy/*.test batches for both upstream interpreter environments. Track prerequisites per configuration, interpreter and batch case. Continue independent checks after any failure or block.

**Prerequisites.** Alongside the backlog record each check, required tools or packages, observed result, earliest dependent item and owner action. Separate Python 3.14 standard-library checks from imports requiring scripts/klippy-requirements.txt. Identify avr-gcc and dependent dictionaries, PRU and OR1K tools, interpreter environments and other gaps from local probes. Name successful C and ARM compilations. Record cargo and rustc versions and first future offline Rust check separately from build results. Installation stays with the owner.

## Data contracts

- First table columns in order are Order, Item, Title, After, Proven by, Size, Issue. Use consecutive positive orders, unique NNN-slug IDs, one bounded PR outcome, none or comma-separated earlier IDs, a named check with an observable result, and S/M/L defined by review scope. Keep Issue empty until assigned, then use #number. One line per row without interior pipes.
- Source index rows pair exact relative paths with one or more item IDs. The prerequisite matrix uses the same IDs. Reject missing, duplicate or stale paths, unknown IDs, forward edges, malformed rows and empty proofs.
- Report scope and PASS, FAIL or BLOCKED with reasons per check and separate totals. Only completed successful checks earn PASS. Name each missing prerequisite and mark affected checks BLOCKED. A failed build or test remains FAIL even when it blocks consumers. Missing tracked fixtures, empty discovery, driver errors and missing expected outputs from successful commands are failures.
- Only the exit policy differs between broad targets. Any FAIL makes both nonzero. With passes and prerequisite blocks alone, ci exits zero and lists outstanding blocks. ci-full exits zero only for a complete pass. ci-fast, run and smoke each require a complete pass in their own scope. Partial verification never authorizes replacement.
- Future parity runs pair original and candidate by baseline revision, case, config, G-code and MCU. Run Klipper's own suite with identical inputs and equivalent dictionary mappings. Verify dictionary compatibility separately. Capture each invocation before scripts/test_klippy.py reuses output paths. Compare outcomes and observable outputs, including raw per-MCU streams with cmp without normalization. Missing evidence, a failed suite or one differing byte prevents replacement. Add simulation for behavior outside batch coverage.

## Risks

- Markdown and filenames could inject commands or escape the checkout. Treat cells solely as data, match paths to tracked inventory and use fixed commands with separate arguments. Never execute proof text.
- Configs and fixtures could redirect writes or select hardware. Use reviewed in-tree fixtures, resolve symlinks and reject escaping paths, limit cleanup to scratch trees created by this invocation and isolate builds in fresh temporary trees with private .config and out/. Preserve local artifacts. All current and future exercises use offline file-only batch mode or simulation. Never invoke download, flash or device targets.
- Stale dictionaries and partial suites can hide regressions. Generate fresh dictionaries keyed by config basename, propagate blocks to consumers and report totals against discovered inputs. Full verification remains required.

## Design direction

None: no page changes.

## Flags
- New dependency: none
- New external service: none
- Schema change: none
- New secret: none
