# Rust migration queue

| Order | Item | Title | After | Proven by | Size | Issue |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 002-capture | Capture pristine upstream batch runs | none | Replay twice yields identical manifests and streams | L | |
| 2 | 003-compare | Pair and compare complete captures | 002-capture | Mutation test rejects missing MCU and single byte drift | M | |
| 3 | 004-harness | Build offline Rust candidate adapter | 003-compare | cargo test --offline passes loopback and dictionary checks | M | |
| 4 | 005-message-codec | Stage Rust message codec | 004-harness | Paired batch and module replay match outputs and MCU bytes | M | |
| 5 | 006-reactor | Stage Rust reactor | 005-message-codec | Paired batch and module replay match outputs and MCU bytes | M | |
| 6 | 007-configuration | Stage Rust configuration | 006-reactor | Paired batch and module replay match outputs and MCU bytes | M | |
| 7 | 008-transport | Stage Rust transport | 007-configuration | Paired batch and module replay match outputs and MCU bytes | M | |
| 8 | 009-mcu-session | Stage Rust MCU session | 008-transport | Paired batch and module replay match outputs and MCU bytes | M | |
| 9 | 010-command-parser | Stage Rust command parser | 009-mcu-session | Paired batch and module replay match outputs and MCU bytes | M | |
| 10 | 011-motion-planner | Stage Rust motion planner | 010-command-parser | Paired batch and module replay match outputs and MCU bytes | M | |
| 11 | 012-host-lifecycle | Stage Rust host lifecycle | 011-motion-planner | Paired batch and module replay match outputs and MCU bytes | M | |
| 12 | 013-diagnostics | Stage Rust diagnostics | 012-host-lifecycle | Paired batch and module replay match outputs and MCU bytes | M | |
| 13 | 014-helper-bindings | Stage Rust helper bindings | 013-diagnostics | Paired batch and module replay match outputs and MCU bytes | L | |
| 14 | 015-packet-framing | Stage Rust packet framing | 014-helper-bindings | Paired batch and module replay match outputs and MCU bytes | M | |
| 15 | 016-serial-queue | Stage Rust serial queue | 015-packet-framing | Paired batch and module replay match outputs and MCU bytes | M | |
| 16 | 017-trapezoid-queue | Stage Rust trapezoid queue | 016-serial-queue | Paired batch and module replay match outputs and MCU bytes | M | |
| 17 | 018-iterative-solver | Stage Rust iterative solver | 017-trapezoid-queue | Paired batch and module replay match outputs and MCU bytes | M | |
| 18 | 019-step-compression | Stage Rust step compression | 018-iterative-solver | Paired batch and module replay match outputs and MCU bytes | M | |
| 19 | 020-step-sync | Stage Rust step sync | 019-step-compression | Paired batch and module replay match outputs and MCU bytes | M | |
| 20 | 021-trigger-dispatch | Stage Rust trigger dispatch | 020-step-sync | Paired batch and module replay match outputs and MCU bytes | M | |
| 21 | 022-kinematic-solvers1 | Stage Rust kinematic solvers (kin_cartesian, kin_delta, kin_deltesian, kin_extruder, kin_idex) | 021-trigger-dispatch | Paired batch and module replay match outputs and MCU bytes | L | |
| 22 | 023-kinematic-solvers2 | Stage Rust kinematic solvers (kin_polar, kin_rotary_delta, kin_shaper, kin_winch) | 022-kinematic-solvers1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 23 | 024-axis-models1 | Stage Rust axis models (__init__, cartesian, corexy, corexz, delta) | 023-kinematic-solvers2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 24 | 025-axis-models2 | Stage Rust axis models (deltesian, extruder, generic_cartesian, hybrid_corexy, hybrid_corexz) | 024-axis-models1 | Paired batch and module replay match outputs and MCU bytes | L | |
| 25 | 026-axis-models3 | Stage Rust axis models (idex_modes, kinematic_stepper, none, polar, rotary_delta) | 025-axis-models2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 26 | 027-axis-models4 | Stage Rust axis models (winch) | 026-axis-models3 | Paired batch and module replay match outputs and MCU bytes | M | |
| 27 | 028-display1 | Stage Rust display (__init__, aip31068_spi, display, display, font8x14) | 027-axis-models4 | Paired batch and module replay match outputs and MCU bytes | L | |
| 28 | 029-display2 | Stage Rust display (hd44780, menu, menu, menu_keys, st7920) | 028-display1 | Paired batch and module replay match outputs and MCU bytes | L | |
| 29 | 030-display3 | Stage Rust display (uc1701, display_status) | 029-display2 | Paired batch and module replay match outputs and MCU bytes | M | |
| 30 | 031-stepper-drivers1 | Stage Rust stepper drivers (tmc, tmc2130, tmc2208, tmc2209, tmc2240) | 030-display3 | Paired batch and module replay match outputs and MCU bytes | L | |
| 31 | 032-stepper-drivers2 | Stage Rust stepper drivers (tmc2660, tmc5160, tmc5262, tmc_uart) | 031-stepper-drivers1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 32 | 033-thermal-control1 | Stage Rust thermal control (adc_temperature, controller_fan, fan, fan_generic, heater_bed) | 032-stepper-drivers2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 33 | 034-thermal-control2 | Stage Rust thermal control (heater_fan, heater_generic, heaters, homing_heaters, pid_calibrate) | 033-thermal-control1 | Paired batch and module replay match outputs and MCU bytes | L | |
| 34 | 035-thermal-control3 | Stage Rust thermal control (spi_temperature, temperature_combined, temperature_fan, temperature_host, temperature_mcu) | 034-thermal-control2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 35 | 036-thermal-control4 | Stage Rust thermal control (temperature_probe, temperature_sensor, temperature_sensors, thermistor, verify_heater) | 035-thermal-control3 | Paired batch and module replay match outputs and MCU bytes | L | |
| 36 | 037-probing1 | Stage Rust probing (bltouch, load_cell, load_cell_probe, manual_probe, probe) | 036-thermal-control4 | Paired batch and module replay match outputs and MCU bytes | L | |
| 37 | 038-probing2 | Stage Rust probing (probe_accuracy, probe_eddy_current) | 037-probing1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 38 | 039-bed-geometry1 | Stage Rust bed geometry (axis_twist_compensation, bed_mesh, bed_screws, bed_tilt, screws_tilt_adjust) | 038-probing2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 39 | 040-bed-geometry2 | Stage Rust bed geometry (skew_correction, z_tilt) | 039-bed-geometry1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 40 | 041-shaping | Stage Rust shaping | 040-bed-geometry2 | Paired batch and module replay match outputs and MCU bytes | M | |
| 41 | 042-acceleration-sensors1 | Stage Rust acceleration sensors (adxl345, bmi160, icm20948, lis2dw, lis3dh) | 041-shaping | Paired batch and module replay match outputs and MCU bytes | L | |
| 42 | 043-acceleration-sensors2 | Stage Rust acceleration sensors (mpu9250) | 042-acceleration-sensors1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 43 | 044-sensor-inputs1 | Stage Rust sensor inputs (adc_scaled, ads1220, ads131m0x, ads1x1x, aht10) | 043-acceleration-sensors2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 44 | 045-sensor-inputs2 | Stage Rust sensor inputs (bme280, cs1237, ds18b20, htu21d, hx71x) | 044-sensor-inputs1 | Paired batch and module replay match outputs and MCU bytes | L | |
| 45 | 046-sensor-inputs3 | Stage Rust sensor inputs (ldc1612, lm75, query_adc, sgp40, sht3x) | 045-sensor-inputs2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 46 | 047-filament-handling1 | Stage Rust filament handling (extruder_stepper, filament_motion_sensor, filament_switch_sensor, firmware_retraction, hall_filament_width_sensor) | 046-sensor-inputs3 | Paired batch and module replay match outputs and MCU bytes | L | |
| 47 | 048-filament-handling2 | Stage Rust filament handling (palette2, tsl1401cl_filament_width_sensor) | 047-filament-handling1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 48 | 049-print-state1 | Stage Rust print state (exclude_object, idle_timeout, pause_resume, print_stats, sdcard_loop) | 048-filament-handling2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 49 | 050-print-state2 | Stage Rust print state (virtual_sdcard) | 049-print-state1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 50 | 051-homing | Stage Rust homing | 050-print-state2 | Paired batch and module replay match outputs and MCU bytes | M | |
| 51 | 052-motion-controls1 | Stage Rust motion controls (delta_calibrate, force_move, gcode_move, manual_stepper, motion_queuing) | 051-homing | Paired batch and module replay match outputs and MCU bytes | L | |
| 52 | 053-motion-controls2 | Stage Rust motion controls (motion_report, stepper_enable, tuning_tower) | 052-motion-controls1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 53 | 054-macro-commands1 | Stage Rust macro commands (delayed_gcode, gcode_arcs, gcode_button, gcode_macro, respond) | 053-motion-controls2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 54 | 055-macro-commands2 | Stage Rust macro commands (save_variables) | 054-macro-commands1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 55 | 056-lighting | Stage Rust lighting | 055-macro-commands2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 56 | 057-bus-clients1 | Stage Rust bus clients (ad5206, bus, canbus_ids, canbus_stats, dac084S085) | 056-lighting | Paired batch and module replay match outputs and MCU bytes | L | |
| 57 | 058-bus-clients2 | Stage Rust bus clients (mcp4018, mcp4451, mcp4728, samd_sercom, sx1509) | 057-bus-clients1 | Paired batch and module replay match outputs and MCU bytes | L | |
| 58 | 059-pin-outputs1 | Stage Rust pin outputs (board_pins, duplicate_pin_override, multi_pin, output_pin, pwm_cycle_time) | 058-bus-clients2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 59 | 060-pin-outputs2 | Stage Rust pin outputs (pwm_tool, servo, static_pwm_clock) | 059-pin-outputs1 | Paired batch and module replay match outputs and MCU bytes | M | |
| 60 | 061-extension-adapters1 | Stage Rust extension adapters (__init__, aio_executor, angle, bulk_sensor, buttons) | 060-pin-outputs2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 61 | 062-extension-adapters2 | Stage Rust extension adapters (error_mcu, garbage_collection, pulse_counter, quad_gantry_level, replicape) | 061-extension-adapters1 | Paired batch and module replay match outputs and MCU bytes | L | |
| 62 | 063-extension-adapters3 | Stage Rust extension adapters (safe_z_home, smart_effector, static_digital_output, statistics, trigger_analog) | 062-extension-adapters2 | Paired batch and module replay match outputs and MCU bytes | L | |
| 63 | 064-extension-adapters4 | Stage Rust extension adapters (z_thermal_adjust) | 063-extension-adapters3 | Paired batch and module replay match outputs and MCU bytes | M | |
| 64 | 065-switch-host | Enable verified host candidates | 064-extension-adapters4 | Full parity gate passes before and after selection | S | |

## Review and replacement rules

Each row is one PR. S covers a selection change, M one interface or small
module group, L a cross-cutting harness or related driver set. Each staged
candidate stays opt-in and adds focused differential tests. Its scope is the
exact paths below. Retain build inputs, headers and data as contracts for
their indexed consumers. Preserve every originating copyright and license
notice in each Rust port under GPL v3 (COPYING). Vendored lib/ stays outside
the rewrite. All exercises are offline file-only batch runs or simulation.
No device access, flashing, downloads or physical execution.

Pin the upstream revision and record interpreter, case, config, G-code,
dictionary inputs and MCU name per invocation. Run Klipper's entire own
suite with original and candidate using identical inputs and equivalent
dictionary mappings. Check dictionary compatibility separately by comparing
command IDs, encodings, responses and constants. Snapshot outputs before
scripts/test_klippy.py reuses paths. Compare exit outcomes, diagnostics and
observable results exactly. Use cmp on each raw MCU stream without
normalization. For generic_cartesian_iqex.test save both default and extboard
streams separately even though both use stm32h723.dict. Pair by the recorded
keys and reject missing, duplicate or extra evidence. Simulate uncovered
behavior and compare event traces. A failed suite, any block, incomplete
evidence or one differing byte forbids switching. Require make ci-full and
the full paired comparison for every replacement.

## Source index

| Path | Item |
| --- | --- |
| klippy/chelper/__init__.py | 014-helper-bindings |
| klippy/chelper/compiler.h | 014-helper-bindings |
| klippy/chelper/itersolve.c | 018-iterative-solver |
| klippy/chelper/itersolve.h | 018-iterative-solver |
| klippy/chelper/kin_cartesian.c | 022-kinematic-solvers1 |
| klippy/chelper/kin_delta.c | 022-kinematic-solvers1 |
| klippy/chelper/kin_deltesian.c | 022-kinematic-solvers1 |
| klippy/chelper/kin_extruder.c | 022-kinematic-solvers1 |
| klippy/chelper/kin_idex.c | 022-kinematic-solvers1 |
| klippy/chelper/kin_polar.c | 023-kinematic-solvers2 |
| klippy/chelper/kin_rotary_delta.c | 023-kinematic-solvers2 |
| klippy/chelper/kin_shaper.c | 023-kinematic-solvers2 |
| klippy/chelper/kin_winch.c | 023-kinematic-solvers2 |
| klippy/chelper/list.h | 014-helper-bindings |
| klippy/chelper/msgblock.c | 015-packet-framing |
| klippy/chelper/msgblock.h | 015-packet-framing |
| klippy/chelper/pollreactor.c | 016-serial-queue |
| klippy/chelper/pollreactor.h | 016-serial-queue |
| klippy/chelper/pyhelper.c | 014-helper-bindings |
| klippy/chelper/pyhelper.h | 014-helper-bindings |
| klippy/chelper/serialqueue.c | 016-serial-queue |
| klippy/chelper/serialqueue.h | 016-serial-queue |
| klippy/chelper/stepcompress.c | 019-step-compression |
| klippy/chelper/stepcompress.h | 019-step-compression |
| klippy/chelper/steppersync.c | 020-step-sync |
| klippy/chelper/steppersync.h | 020-step-sync |
| klippy/chelper/trapq.c | 017-trapezoid-queue |
| klippy/chelper/trapq.h | 017-trapezoid-queue |
| klippy/chelper/trdispatch.c | 021-trigger-dispatch |
| klippy/clocksync.py | 008-transport |
| klippy/configfile.py | 007-configuration |
| klippy/console.py | 013-diagnostics |
| klippy/extras/__init__.py | 061-extension-adapters1 |
| klippy/extras/ad5206.py | 057-bus-clients1 |
| klippy/extras/adc_scaled.py | 044-sensor-inputs1 |
| klippy/extras/adc_temperature.py | 033-thermal-control1 |
| klippy/extras/ads1220.py | 044-sensor-inputs1 |
| klippy/extras/ads131m0x.py | 044-sensor-inputs1 |
| klippy/extras/ads1x1x.py | 044-sensor-inputs1 |
| klippy/extras/adxl345.py | 042-acceleration-sensors1 |
| klippy/extras/aht10.py | 044-sensor-inputs1 |
| klippy/extras/aio_executor.py | 061-extension-adapters1 |
| klippy/extras/angle.py | 061-extension-adapters1 |
| klippy/extras/axis_twist_compensation.py | 039-bed-geometry1 |
| klippy/extras/bed_mesh.py | 039-bed-geometry1 |
| klippy/extras/bed_screws.py | 039-bed-geometry1 |
| klippy/extras/bed_tilt.py | 039-bed-geometry1 |
| klippy/extras/bltouch.py | 037-probing1 |
| klippy/extras/bme280.py | 045-sensor-inputs2 |
| klippy/extras/bmi160.py | 042-acceleration-sensors1 |
| klippy/extras/board_pins.py | 059-pin-outputs1 |
| klippy/extras/bulk_sensor.py | 061-extension-adapters1 |
| klippy/extras/bus.py | 057-bus-clients1 |
| klippy/extras/buttons.py | 061-extension-adapters1 |
| klippy/extras/canbus_ids.py | 057-bus-clients1 |
| klippy/extras/canbus_stats.py | 057-bus-clients1 |
| klippy/extras/controller_fan.py | 033-thermal-control1 |
| klippy/extras/cs1237.py | 045-sensor-inputs2 |
| klippy/extras/dac084S085.py | 057-bus-clients1 |
| klippy/extras/delayed_gcode.py | 054-macro-commands1 |
| klippy/extras/delta_calibrate.py | 052-motion-controls1 |
| klippy/extras/display/__init__.py | 028-display1 |
| klippy/extras/display/aip31068_spi.py | 028-display1 |
| klippy/extras/display/display.cfg | 028-display1 |
| klippy/extras/display/display.py | 028-display1 |
| klippy/extras/display/font8x14.py | 028-display1 |
| klippy/extras/display/hd44780.py | 029-display2 |
| klippy/extras/display/menu.cfg | 029-display2 |
| klippy/extras/display/menu.py | 029-display2 |
| klippy/extras/display/menu_keys.py | 029-display2 |
| klippy/extras/display/st7920.py | 029-display2 |
| klippy/extras/display/uc1701.py | 030-display3 |
| klippy/extras/display_status.py | 030-display3 |
| klippy/extras/dotstar.py | 056-lighting |
| klippy/extras/ds18b20.py | 045-sensor-inputs2 |
| klippy/extras/duplicate_pin_override.py | 059-pin-outputs1 |
| klippy/extras/endstop_phase.py | 051-homing |
| klippy/extras/error_mcu.py | 062-extension-adapters2 |
| klippy/extras/exclude_object.py | 049-print-state1 |
| klippy/extras/extruder_stepper.py | 047-filament-handling1 |
| klippy/extras/fan.py | 033-thermal-control1 |
| klippy/extras/fan_generic.py | 033-thermal-control1 |
| klippy/extras/filament_motion_sensor.py | 047-filament-handling1 |
| klippy/extras/filament_switch_sensor.py | 047-filament-handling1 |
| klippy/extras/firmware_retraction.py | 047-filament-handling1 |
| klippy/extras/force_move.py | 052-motion-controls1 |
| klippy/extras/garbage_collection.py | 062-extension-adapters2 |
| klippy/extras/gcode_arcs.py | 054-macro-commands1 |
| klippy/extras/gcode_button.py | 054-macro-commands1 |
| klippy/extras/gcode_macro.py | 054-macro-commands1 |
| klippy/extras/gcode_move.py | 052-motion-controls1 |
| klippy/extras/hall_filament_width_sensor.py | 047-filament-handling1 |
| klippy/extras/heater_bed.py | 033-thermal-control1 |
| klippy/extras/heater_fan.py | 034-thermal-control2 |
| klippy/extras/heater_generic.py | 034-thermal-control2 |
| klippy/extras/heaters.py | 034-thermal-control2 |
| klippy/extras/homing.py | 051-homing |
| klippy/extras/homing_heaters.py | 034-thermal-control2 |
| klippy/extras/homing_override.py | 051-homing |
| klippy/extras/htu21d.py | 045-sensor-inputs2 |
| klippy/extras/hx71x.py | 045-sensor-inputs2 |
| klippy/extras/icm20948.py | 042-acceleration-sensors1 |
| klippy/extras/idle_timeout.py | 049-print-state1 |
| klippy/extras/input_shaper.py | 041-shaping |
| klippy/extras/ldc1612.py | 046-sensor-inputs3 |
| klippy/extras/led.py | 056-lighting |
| klippy/extras/lis2dw.py | 042-acceleration-sensors1 |
| klippy/extras/lis3dh.py | 042-acceleration-sensors1 |
| klippy/extras/lm75.py | 046-sensor-inputs3 |
| klippy/extras/load_cell.py | 037-probing1 |
| klippy/extras/load_cell_probe.py | 037-probing1 |
| klippy/extras/manual_probe.py | 037-probing1 |
| klippy/extras/manual_stepper.py | 052-motion-controls1 |
| klippy/extras/mcp4018.py | 058-bus-clients2 |
| klippy/extras/mcp4451.py | 058-bus-clients2 |
| klippy/extras/mcp4728.py | 058-bus-clients2 |
| klippy/extras/motion_queuing.py | 052-motion-controls1 |
| klippy/extras/motion_report.py | 053-motion-controls2 |
| klippy/extras/mpu9250.py | 043-acceleration-sensors2 |
| klippy/extras/multi_pin.py | 059-pin-outputs1 |
| klippy/extras/neopixel.py | 056-lighting |
| klippy/extras/output_pin.py | 059-pin-outputs1 |
| klippy/extras/palette2.py | 048-filament-handling2 |
| klippy/extras/pause_resume.py | 049-print-state1 |
| klippy/extras/pca9533.py | 056-lighting |
| klippy/extras/pca9632.py | 056-lighting |
| klippy/extras/pid_calibrate.py | 034-thermal-control2 |
| klippy/extras/print_stats.py | 049-print-state1 |
| klippy/extras/probe.py | 037-probing1 |
| klippy/extras/probe_accuracy.py | 038-probing2 |
| klippy/extras/probe_eddy_current.py | 038-probing2 |
| klippy/extras/pulse_counter.py | 062-extension-adapters2 |
| klippy/extras/pwm_cycle_time.py | 059-pin-outputs1 |
| klippy/extras/pwm_tool.py | 060-pin-outputs2 |
| klippy/extras/quad_gantry_level.py | 062-extension-adapters2 |
| klippy/extras/query_adc.py | 046-sensor-inputs3 |
| klippy/extras/query_endstops.py | 051-homing |
| klippy/extras/replicape.py | 062-extension-adapters2 |
| klippy/extras/resonance_tester.py | 041-shaping |
| klippy/extras/respond.py | 054-macro-commands1 |
| klippy/extras/safe_z_home.py | 063-extension-adapters3 |
| klippy/extras/samd_sercom.py | 058-bus-clients2 |
| klippy/extras/save_variables.py | 055-macro-commands2 |
| klippy/extras/screws_tilt_adjust.py | 039-bed-geometry1 |
| klippy/extras/sdcard_loop.py | 049-print-state1 |
| klippy/extras/servo.py | 060-pin-outputs2 |
| klippy/extras/sgp40.py | 046-sensor-inputs3 |
| klippy/extras/shaper_calibrate.py | 041-shaping |
| klippy/extras/shaper_defs.py | 041-shaping |
| klippy/extras/sht3x.py | 046-sensor-inputs3 |
| klippy/extras/skew_correction.py | 040-bed-geometry2 |
| klippy/extras/smart_effector.py | 063-extension-adapters3 |
| klippy/extras/spi_temperature.py | 035-thermal-control3 |
| klippy/extras/static_digital_output.py | 063-extension-adapters3 |
| klippy/extras/static_pwm_clock.py | 060-pin-outputs2 |
| klippy/extras/statistics.py | 063-extension-adapters3 |
| klippy/extras/stepper_enable.py | 053-motion-controls2 |
| klippy/extras/sx1509.py | 058-bus-clients2 |
| klippy/extras/temperature_combined.py | 035-thermal-control3 |
| klippy/extras/temperature_fan.py | 035-thermal-control3 |
| klippy/extras/temperature_host.py | 035-thermal-control3 |
| klippy/extras/temperature_mcu.py | 035-thermal-control3 |
| klippy/extras/temperature_probe.py | 036-thermal-control4 |
| klippy/extras/temperature_sensor.py | 036-thermal-control4 |
| klippy/extras/temperature_sensors.cfg | 036-thermal-control4 |
| klippy/extras/thermistor.py | 036-thermal-control4 |
| klippy/extras/tmc.py | 031-stepper-drivers1 |
| klippy/extras/tmc2130.py | 031-stepper-drivers1 |
| klippy/extras/tmc2208.py | 031-stepper-drivers1 |
| klippy/extras/tmc2209.py | 031-stepper-drivers1 |
| klippy/extras/tmc2240.py | 031-stepper-drivers1 |
| klippy/extras/tmc2660.py | 032-stepper-drivers2 |
| klippy/extras/tmc5160.py | 032-stepper-drivers2 |
| klippy/extras/tmc5262.py | 032-stepper-drivers2 |
| klippy/extras/tmc_uart.py | 032-stepper-drivers2 |
| klippy/extras/trigger_analog.py | 063-extension-adapters3 |
| klippy/extras/tsl1401cl_filament_width_sensor.py | 048-filament-handling2 |
| klippy/extras/tuning_tower.py | 053-motion-controls2 |
| klippy/extras/verify_heater.py | 036-thermal-control4 |
| klippy/extras/virtual_sdcard.py | 050-print-state2 |
| klippy/extras/z_thermal_adjust.py | 064-extension-adapters4 |
| klippy/extras/z_tilt.py | 040-bed-geometry2 |
| klippy/gcode.py | 010-command-parser |
| klippy/kinematics/__init__.py | 024-axis-models1 |
| klippy/kinematics/cartesian.py | 024-axis-models1 |
| klippy/kinematics/corexy.py | 024-axis-models1 |
| klippy/kinematics/corexz.py | 024-axis-models1 |
| klippy/kinematics/delta.py | 024-axis-models1 |
| klippy/kinematics/deltesian.py | 025-axis-models2 |
| klippy/kinematics/extruder.py | 025-axis-models2 |
| klippy/kinematics/generic_cartesian.py | 025-axis-models2 |
| klippy/kinematics/hybrid_corexy.py | 025-axis-models2 |
| klippy/kinematics/hybrid_corexz.py | 025-axis-models2 |
| klippy/kinematics/idex_modes.py | 026-axis-models3 |
| klippy/kinematics/kinematic_stepper.py | 026-axis-models3 |
| klippy/kinematics/none.py | 026-axis-models3 |
| klippy/kinematics/polar.py | 026-axis-models3 |
| klippy/kinematics/rotary_delta.py | 026-axis-models3 |
| klippy/kinematics/winch.py | 027-axis-models4 |
| klippy/klippy.py | 012-host-lifecycle |
| klippy/mathutil.py | 011-motion-planner |
| klippy/mcu.py | 009-mcu-session |
| klippy/msgproto.py | 005-message-codec |
| klippy/parsedump.py | 013-diagnostics |
| klippy/pins.py | 007-configuration |
| klippy/queuelogger.py | 006-reactor |
| klippy/reactor.py | 006-reactor |
| klippy/serialhdl.py | 008-transport |
| klippy/stepper.py | 011-motion-planner |
| klippy/toolhead.py | 011-motion-planner |
| klippy/util.py | 006-reactor |
| klippy/webhooks.py | 012-host-lifecycle |
