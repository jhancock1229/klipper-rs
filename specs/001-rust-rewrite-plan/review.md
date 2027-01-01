# Review: 001-rust-rewrite-plan

Diff: b19003aec2537f4f6fb9d10c94265cbea1ae70a5..57dee955d0abb9c768c1f263c8c3c09a1c175b0e

## Findings

### F1. Batch configuration can redirect writes outside the scratch tree
Severity: blocking
Where: scripts/factory.py:261
Breaks: Plan Risks, security checklist on destructive path operations

The validator treats a leading tilde in a fixture filename as a directory under the scratch root. Klipper's save_variables module expands it to a home directory and can create or overwrite the file during a batch run. Reject home-relative paths and validate the effective values Klipper will use, including multiline options, before launch. Test that an escaping filename is rejected and an outside sentinel stays unchanged.

### F2. Missing SciPy turns an unavailable batch check into a failure
Severity: blocking
Where: scripts/factory.py:302
Breaks: AC5, AC6, plan Checks

With the host packages and atmega2560.dict available, load_cell.test runs even when SciPy is absent. Its notch filters require scipy.signal, loaded only during configuration. The resulting nonzero exit counts as FAIL and makes ci fail. Probe SciPy per interpreter and report the affected case as BLOCKED when absent, naming scripts/tests-requirements.txt. Test that unrelated cases still run and genuine batch failures still count as FAIL.

### F3. A successful batch command can pass without producing MCU output
Severity: blocking
Where: scripts/factory.py:310
Breaks: AC6, plan Data contracts

The driver accepts exit zero alone. scripts/test_klippy.py removes matching outputs after each invocation and succeeds even if none exists. A regression that stops writing one MCU stream can therefore pass both broad targets. Check expected outputs for each successful invocation before cleanup or reuse, accounting for SHOULD_FAIL cases. Test that both goals fail when a multi-MCU invocation exits zero with one stream missing.

### F4. The tests do not exercise the broad goals' exit policies
Severity: blocking
Where: test/factory/test_driver.py:33
Breaks: AC6, T6

test_policy manually feeds one Report and calls exit with both boolean values. It would still pass if main selected strict mode for ci or omitted broad verification from ci-full. Exercise both goal names through main with controlled external outcomes. Compare checks and totals and assert exit codes for complete success, a prerequisite block, and a failure alongside a block. Verify an independent later check actually runs.

Blocking findings: 4
