# Tasks: 001-rust-rewrite-plan

## T1. Isolate factory goals and bootstrap ci-fast with syntax checks and validator fixture tests
Criteria: AC1, AC2, AC3, AC4, AC5, AC6
Run make ci-fast before this and every subsequent commit. Include live inventory validation once the full roadmap exists in T3.
Check: Run python3 -m unittest discover -s test/factory -p 'test_backlog.py' on a valid table and mutations for reordered columns, missing blank Issue cells, duplicate IDs, forward edges, unknown sizes, absent proof, invalid prerequisite links and missing paths. Require rejection of every mutation.

## T2. Write the reference, host and C helper backlog
Criteria: AC1, AC2, AC3, AC4, AC7, AC8
Check: Reconcile git ls-files klippy with the index in docs/backlog.md. Review each row against the size legend and earlier dependencies. Trace a multi-MCU case through capture, comparison and gated switch. Verify offline operation and source notice retention apply to every port.

## T3. Complete firmware coverage and document prerequisites
Criteria: AC1, AC2, AC3, AC4, AC5, AC7
Check: Run python3 scripts/check_backlog.py against the complete table and git ls-files klippy src. Require zero unmapped files. Cross-check src/Kconfig and test/configs against board and variant rows. Verify every missing prerequisite names its earliest affected item and every proof gives an observable result.

## T4. Implement run and smoke
Criteria: AC4, AC6, AC7
Check: Run make run and make smoke in a clean checkout without .config or out/. Require expected identify fields, accepted length and rejection of a damaged frame. Run python3 -m unittest discover -s test/factory -p 'test_protocol.py' to prove an incorrect expectation fails. Verify neither goal creates firmware state.

## T5. Add regression tests for ci-fast failure propagation and goal isolation
Criteria: AC1, AC2, AC3, AC5, AC6, AC7
Check: Run make ci-fast and confirm it reports source and test counts. Run make ci-fast PYTHON=false and require nonzero status. Verify mixed goals are rejected before firmware setup in a disposable checkout.

## T6. Implement ci and ci-full with shared checks and distinct exit policies
Criteria: AC4, AC5, AC6, AC7, AC8
Check: Run make ci-fast including driver tests for both modes. Require identical check lists and totals, both zero on complete success, only ci zero with passes and a missing tool, and both nonzero for failed subprocesses even alongside blocks. Test empty discovery, stale dictionaries and missing outputs. Verify independent checks still run and blocked consumers never count as passes.

## T7. Reconcile the prerequisite matrix with local verification results
Criteria: AC1, AC2, AC5, AC6, AC7, AC8
Check: Run make ci and make ci-full offline and compare both reports with scripts/ci-build.sh and the matrix. With only prerequisite gaps, require ci to exit zero and ci-full nonzero. Verify host and ARM work runs independently of AVR and Python package blocks. Compare the first table with the Factory View column order and item sequence. Run make ci-fast after updating the matrix. Inspect git diff dev and git status --short for preserved notices, COPYING, upstream tests and build state. Verify git rev-parse master matches its pre-work value.
