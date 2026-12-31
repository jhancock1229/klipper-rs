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
| 27 | 028-display1 | Stage Rust display (__init__, aip31068_spi, display.cfg, display.py, font8x14) | 027-axis-models4 | Paired batch and module replay match outputs and MCU bytes | L | |
| 28 | 029-display2 | Stage Rust display (hd44780, menu.cfg, menu.py, menu_keys, st7920) | 028-display1 | Paired batch and module replay match outputs and MCU bytes | L | |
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
| 65 | 066-firmware-abi | Stage Rust firmware ABI | 065-switch-host | Simulator replay matches reference events and wire bytes | L | |
| 66 | 067-command-codec | Stage Rust command codec | 066-firmware-abi | Simulator replay matches reference events and wire bytes | L | |
| 67 | 068-scheduler | Stage Rust scheduler | 067-command-codec | Simulator replay matches reference events and wire bytes | M | |
| 68 | 069-trigger-timing | Stage Rust trigger timing | 068-scheduler | Simulator replay matches reference events and wire bytes | L | |
| 69 | 070-pin-commands | Stage Rust pin commands | 069-trigger-timing | Simulator replay matches reference events and wire bytes | L | |
| 70 | 071-spi-commands | Stage Rust SPI commands | 070-pin-commands | Simulator replay matches reference events and wire bytes | M | |
| 71 | 072-i2c-commands | Stage Rust I2C commands | 071-spi-commands | Simulator replay matches reference events and wire bytes | M | |
| 72 | 073-sd-and-uart | Stage Rust SD and UART | 072-i2c-commands | Simulator replay matches reference events and wire bytes | M | |
| 73 | 074-sensor-buffers | Stage Rust sensor buffers | 073-sd-and-uart | Simulator replay matches reference events and wire bytes | M | |
| 74 | 075-sensor-sampling1 | Stage Rust sensor sampling (sensor_ads1220, sensor_ads131m0x, sensor_adxl345, sensor_angle, sensor_bmi160) | 074-sensor-buffers | Simulator replay matches reference events and wire bytes | L | |
| 75 | 076-sensor-sampling2 | Stage Rust sensor sampling (sensor_cs1237, sensor_hx71x, sensor_icm20948, sensor_ldc1612, sensor_lis2dw) | 075-sensor-sampling1 | Simulator replay matches reference events and wire bytes | L | |
| 76 | 077-sensor-sampling3 | Stage Rust sensor sampling (sensor_mpu9250, thermocouple) | 076-sensor-sampling2 | Simulator replay matches reference events and wire bytes | M | |
| 77 | 078-panel-io | Stage Rust panel IO | 077-sensor-sampling3 | Simulator replay matches reference events and wire bytes | L | |
| 78 | 079-generic-runtime1 | Stage Rust generic runtime (alloc, crc16_ccitt, gpio, io, irq) | 078-panel-io | Simulator replay matches reference events and wire bytes | L | |
| 79 | 080-generic-runtime2 | Bind Rust generic runtime to misc.h and pgm.h | 079-generic-runtime1 | Simulator replay matches reference events and wire bytes | M | |
| 80 | 081-arm-startup1 | Stage Rust ARM startup (armcm_boot.c, armcm_boot.h, armcm_irq, armcm_link.lds.S, armcm_reset.c) | 080-generic-runtime2 | Simulator replay matches reference events and wire bytes | L | |
| 81 | 082-arm-startup2 | Bind ARM reset declarations to the Rust startup code | 081-arm-startup1 | Simulator replay matches reference events and wire bytes | M | |
| 82 | 083-timer-irq | Stage Rust timer IRQ | 082-arm-startup2 | Simulator replay matches reference events and wire bytes | M | |
| 83 | 084-can-framing | Stage Rust CAN framing | 083-timer-irq | Simulator replay matches reference events and wire bytes | M | |
| 84 | 085-usb-endpoints1 | Stage Rust USB endpoints (usb_canbus, usb_cdc.c, usb_cdc.h, usb_cdc_ep, usbstd) | 084-can-framing | Simulator replay matches reference events and wire bytes | L | |
| 85 | 086-usb-endpoints2 | Check Rust CDC descriptors against usbstd_cdc.h | 085-usb-endpoints1 | Simulator replay matches reference events and wire bytes | M | |
| 86 | 087-serial-irq | Stage Rust serial IRQ | 086-usb-endpoints2 | Simulator replay matches reference events and wire bytes | M | |
| 87 | 088-host-simulator1 | Stage Rust host simulator (Kconfig, Makefile, gpio, main, serial) | 087-serial-irq | Simulator replay matches reference events and wire bytes | L | |
| 88 | 089-host-simulator2 | Stage Rust host simulator (timer) | 088-host-simulator1 | Simulator replay matches reference events and wire bytes | M | |
| 89 | 090-switch-simulator | Enable verified simulator candidates | 089-host-simulator2 | Full parity gate passes before and after selection | S | |
| 90 | 091-linux-startup1 | Stage Rust linux process startup (Kconfig, Makefile, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | M | |
| 91 | 092-linux-timers1 | Stage Rust linux process timers (hard_pwm.c, timer.c, watchdog.c) | 091-linux-startup1 | Kconfig builds link and simulated register traces match | M | |
| 92 | 093-linux-buses1 | Stage Rust linux process buses (i2c.c, spidev.c) | 092-linux-timers1 | Kconfig builds link and simulated register traces match | M | |
| 93 | 094-linux-transport1 | Stage Rust linux process transport (console.c) | 093-linux-buses1 | Kconfig builds link and simulated register traces match | M | |
| 94 | 095-linux-drivers1 | Stage Rust linux process drivers (analog.c, gpio.c, gpio.h, pca9685.c, sensor_ds18b20.c) | 094-linux-transport1 | Kconfig builds link and simulated register traces match | L | |
| 95 | 096-switch-linux | Enable verified linux candidates | 095-linux-drivers1 | Full parity gate passes before and after selection | S | |
| 96 | 097-avr-startup1 | Stage Rust avr ATmega AT90USB LGT8F startup (Kconfig, Makefile, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | M | |
| 97 | 098-avr-timers1 | Stage Rust avr ATmega AT90USB LGT8F timers (hard_pwm.c, irq.h, timer.c, watchdog.c) | 097-avr-startup1 | Kconfig builds link and simulated register traces match | M | |
| 98 | 099-avr-buses1 | Stage Rust avr ATmega AT90USB LGT8F buses (i2c.c, spi.c) | 098-avr-timers1 | Kconfig builds link and simulated register traces match | M | |
| 99 | 100-avr-transport1 | Stage Rust avr ATmega AT90USB LGT8F transport (serial.c, usbserial.c) | 099-avr-buses1 | Kconfig builds link and simulated register traces match | M | |
| 100 | 101-avr-drivers1 | Stage Rust avr ATmega AT90USB LGT8F drivers (adc.c, gpio.c, gpio.h, pgm.h) | 100-avr-transport1 | Kconfig builds link and simulated register traces match | M | |
| 101 | 102-switch-avr | Enable verified avr candidates | 101-avr-drivers1 | Full parity gate passes before and after selection | S | |
| 102 | 103-ar100-startup1 | Stage Rust ar100 A64 startup (Kconfig, Makefile, ar100.ld, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | L | |
| 103 | 104-ar100-timers1 | Stage Rust ar100 A64 timers (timer.c, timer.h) | 103-ar100-startup1 | Kconfig builds link and simulated register traces match | M | |
| 104 | 105-ar100-transport1 | Stage Rust ar100 A64 transport (serial.c, serial.h) | 104-ar100-timers1 | Kconfig builds link and simulated register traces match | M | |
| 105 | 106-ar100-drivers1 | Stage Rust ar100 A64 drivers (gpio.c, gpio.h, util.c, util.h) | 105-ar100-transport1 | Kconfig builds link and simulated register traces match | M | |
| 106 | 107-switch-ar100 | Enable verified ar100 candidates | 106-ar100-drivers1 | Full parity gate passes before and after selection | S | |
| 107 | 108-pru-startup1 | Stage Rust pru BeagleBone startup (Kconfig, Makefile, internal.h, main.c, pru.lds) | 090-switch-simulator | Kconfig builds link and simulated register traces match | L | |
| 108 | 109-pru-drivers1 | Stage Rust pru BeagleBone drivers (adc.c, gpio.c, gpio.h, intc_map_0.h, pru0.c) | 108-pru-startup1 | Kconfig builds link and simulated register traces match | L | |
| 109 | 110-pru-drivers2 | Stage Rust pru BeagleBone drivers (resource_table.h) | 109-pru-drivers1 | Kconfig builds link and simulated register traces match | M | |
| 110 | 111-switch-pru | Enable verified pru candidates | 110-pru-drivers2 | Full parity gate passes before and after selection | S | |
| 111 | 112-atsam-startup1 | Stage Rust atsam SAM3 SAM4 SAME70 startup (Kconfig, Makefile, internal.h, main.c, sam4_cache.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | L | |
| 112 | 113-atsam-startup2 | Stage Rust atsam SAM3 SAM4 SAME70 startup (sam4s_sysinit.c, same70_link.lds.S, same70_sysinit.c) | 112-atsam-startup1 | Kconfig builds link and simulated register traces match | M | |
| 113 | 114-atsam-timers1 | Stage Rust atsam SAM3 SAM4 SAME70 timers (hard_pwm.c) | 113-atsam-startup2 | Kconfig builds link and simulated register traces match | M | |
| 114 | 115-atsam-buses1 | Stage Rust atsam SAM3 SAM4 SAME70 buses (i2c.c, same70_i2c.h, spi.c) | 114-atsam-timers1 | Kconfig builds link and simulated register traces match | M | |
| 115 | 116-atsam-transport1 | Stage Rust atsam SAM3 SAM4 SAME70 transport (fdcan.c, sam3_usb.c, sam4_usb.c, same70_usb.h, serial.c) | 115-atsam-buses1 | Kconfig builds link and simulated register traces match | L | |
| 116 | 117-atsam-drivers1 | Stage Rust atsam SAM3 SAM4 SAME70 drivers (adc.c, chipid.c, gpio.c, gpio.h, sam4e_afec.c) | 116-atsam-transport1 | Kconfig builds link and simulated register traces match | L | |
| 117 | 118-atsam-drivers2 | Stage Rust atsam SAM3 SAM4 SAME70 drivers (same70_afec.h) | 117-atsam-drivers1 | Kconfig builds link and simulated register traces match | M | |
| 118 | 119-switch-atsam | Enable verified atsam candidates | 118-atsam-drivers2 | Full parity gate passes before and after selection | S | |
| 119 | 120-atsamd-startup1 | Stage Rust atsamd SAMC21 SAMD21 SAMD51 SAME5x startup (Kconfig, Makefile, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | M | |
| 120 | 121-atsamd-timers1 | Stage Rust atsamd SAMC21 SAMD21 SAMD51 SAME5x timers (clock.c, hard_pwm.c, samc21_clock.c, samd51_clock.c, samd51_watchdog.c) | 120-atsamd-startup1 | Kconfig builds link and simulated register traces match | L | |
| 121 | 122-atsamd-timers2 | Stage Rust atsamd SAMC21 SAMD21 SAMD51 SAME5x timers (timer.c, watchdog.c) | 121-atsamd-timers1 | Kconfig builds link and simulated register traces match | M | |
| 122 | 123-atsamd-buses1 | Stage Rust atsamd SAMC21 SAMD21 SAMD51 SAME5x buses (i2c.c, sercom.c, spi.c) | 122-atsamd-timers2 | Kconfig builds link and simulated register traces match | M | |
| 123 | 124-atsamd-transport1 | Stage Rust atsamd SAMC21 SAMD21 SAMD51 SAME5x transport (fdcan.c, serial.c, usbserial.c) | 123-atsamd-buses1 | Kconfig builds link and simulated register traces match | M | |
| 124 | 125-atsamd-drivers1 | Stage Rust atsamd SAMC21 SAMD21 SAMD51 SAME5x drivers (adc.c, chipid.c, gpio.c, gpio.h) | 124-atsamd-transport1 | Kconfig builds link and simulated register traces match | M | |
| 125 | 126-switch-atsamd | Enable verified atsamd candidates | 125-atsamd-drivers1 | Full parity gate passes before and after selection | S | |
| 126 | 127-hc32f460-startup1 | Stage Rust hc32f460 serial startup (Kconfig, Makefile, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | M | |
| 127 | 128-hc32f460-timers1 | Stage Rust hc32f460 serial timers (hard_pwm.c, interrupts.c) | 127-hc32f460-startup1 | Kconfig builds link and simulated register traces match | M | |
| 128 | 129-hc32f460-transport1 | Stage Rust hc32f460 serial transport (serial.c) | 128-hc32f460-timers1 | Kconfig builds link and simulated register traces match | M | |
| 129 | 130-hc32f460-drivers1 | Stage Rust hc32f460 serial drivers (adc.c, gpio.c, gpio.h) | 129-hc32f460-transport1 | Kconfig builds link and simulated register traces match | M | |
| 130 | 131-switch-hc32f460 | Enable verified hc32f460 candidates | 130-hc32f460-drivers1 | Full parity gate passes before and after selection | S | |
| 131 | 132-lpc176x-startup1 | Stage Rust lpc176x 1768 1769 startup (Kconfig, Makefile, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | M | |
| 132 | 133-lpc176x-timers1 | Stage Rust lpc176x 1768 1769 timers (hard_pwm.c) | 132-lpc176x-startup1 | Kconfig builds link and simulated register traces match | M | |
| 133 | 134-lpc176x-buses1 | Stage Rust lpc176x 1768 1769 buses (i2c.c, spi.c) | 133-lpc176x-timers1 | Kconfig builds link and simulated register traces match | M | |
| 134 | 135-lpc176x-transport1 | Stage Rust lpc176x 1768 1769 transport (can.c, serial.c, usb_cdc_ep.h, usbserial.c) | 134-lpc176x-buses1 | Kconfig builds link and simulated register traces match | M | |
| 135 | 136-lpc176x-drivers1 | Stage Rust lpc176x 1768 1769 drivers (adc.c, chipid.c, gpio.c, gpio.h) | 135-lpc176x-transport1 | Kconfig builds link and simulated register traces match | M | |
| 136 | 137-switch-lpc176x | Enable verified lpc176x candidates | 136-lpc176x-drivers1 | Full parity gate passes before and after selection | S | |
| 137 | 138-rp2040-startup1 | Stage Rust rp2040 RP2040 RP235x startup (Kconfig, Makefile, bootrom.c, internal.h, main.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | L | |
| 138 | 139-rp2040-startup2 | Stage Rust rp2040 RP2040 RP235x startup (rp2350_bootrom.c, rpxxxx_link.lds.S) | 138-rp2040-startup1 | Kconfig builds link and simulated register traces match | M | |
| 139 | 140-rp2040-timers1 | Stage Rust rp2040 RP2040 RP235x timers (hard_pwm.c, timer.c, watchdog.c) | 139-rp2040-startup2 | Kconfig builds link and simulated register traces match | M | |
| 140 | 141-rp2040-buses1 | Stage Rust rp2040 RP2040 RP235x buses (i2c.c, spi.c) | 140-rp2040-timers1 | Kconfig builds link and simulated register traces match | M | |
| 141 | 142-rp2040-transport1 | Stage Rust rp2040 RP2040 RP235x transport (can.c, serial.c, usbserial.c) | 141-rp2040-buses1 | Kconfig builds link and simulated register traces match | M | |
| 142 | 143-rp2040-drivers1 | Stage Rust rp2040 RP2040 RP235x drivers (adc.c, chipid.c, gpio.c, gpio.h) | 142-rp2040-transport1 | Kconfig builds link and simulated register traces match | M | |
| 143 | 144-switch-rp2040 | Enable verified rp2040 candidates | 143-rp2040-drivers1 | Full parity gate passes before and after selection | S | |
| 144 | 145-stm32-startup1 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x startup (Kconfig, Makefile, dfu_reboot.c, internal.h, stm32f0.c) | 090-switch-simulator | Kconfig builds link and simulated register traces match | L | |
| 145 | 146-stm32-startup2 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x startup (stm32f1.c, stm32f4.c, stm32f7.c, stm32g0.c, stm32g4.c) | 145-stm32-startup1 | Kconfig builds link and simulated register traces match | L | |
| 146 | 147-stm32-startup3 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x startup (stm32h7.c, stm32l4.c) | 146-stm32-startup2 | Kconfig builds link and simulated register traces match | M | |
| 147 | 148-stm32-timers1 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x timers (clockline.c, hard_pwm.c, stm32f0_timer.c, watchdog.c) | 147-stm32-startup3 | Kconfig builds link and simulated register traces match | M | |
| 148 | 149-stm32-buses1 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x buses (i2c.c, sdio.c, sdio.h, spi.c, stm32f0_i2c.c) | 148-stm32-timers1 | Kconfig builds link and simulated register traces match | L | |
| 149 | 150-stm32-buses2 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x buses (stm32h7_spi.c) | 149-stm32-buses1 | Kconfig builds link and simulated register traces match | M | |
| 150 | 151-stm32-transport1 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x transport (can.c, fdcan.c, serial.c, stm32f0_serial.c, usbfs.c) | 150-stm32-buses2 | Kconfig builds link and simulated register traces match | L | |
| 151 | 152-stm32-transport2 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x transport (usbotg.c) | 151-stm32-transport1 | Kconfig builds link and simulated register traces match | M | |
| 152 | 153-stm32-drivers1 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x drivers (adc.c, chipid.c, gpio.c, gpio.h, gpioperiph.c) | 152-stm32-transport2 | Kconfig builds link and simulated register traces match | L | |
| 153 | 154-stm32-drivers2 | Stage Rust stm32 F0 F1 F2 F4 F7 G0 G4 H7 L4 N32G45x drivers (n32g45x_adc.c, stm32f0_adc.c, stm32h7_adc.c, stm32h7_gpio.c) | 153-stm32-drivers1 | Kconfig builds link and simulated register traces match | M | |
| 154 | 155-switch-stm32 | Enable verified stm32 candidates | 154-stm32-drivers2 | Full parity gate passes before and after selection | S | |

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

## Processor coverage

Each entry starts the family work for all processor choices in its Kconfig.
Follow that family through its switch, exercising each supported transport,
clock and pin selection in simulation. Extend the reference fixtures for
choices absent from test/configs before enabling them. A build of one
choice supplies evidence only for that configuration.

- 103-ar100-startup1 covers ar100.
- 112-atsam-startup1 covers SAM3X8E, SAM3X8C, SAM4S8C, SAM4E8E, SAME70Q20B.
- 120-atsamd-startup1 covers SAMC21G18, SAMD21G18, SAMD21E18, SAMD21J18, SAMD21E15, SAMD51G19, SAMD51J19, SAMD51N19, SAMD51P20, SAME51J19, SAME51N19, SAME54P20.
- 097-avr-startup1 covers atmega2560, atmega1280, at90usb1286, at90usb646, atmega32u4, atmega1284p, atmega644p, atmega328p, atmega328, atmega168, lgt8f328p.
- 127-hc32f460-startup1 covers hc32f460.
- 091-linux-startup1 covers linux.
- 132-lpc176x-startup1 covers LPC1768, LPC1769.
- 108-pru-startup1 covers pru.
- 138-rp2040-startup1 covers RP2040, RP2350.
- 088-host-simulator1 covers simulator.
- 145-stm32-startup1 covers STM32F103, STM32F207, STM32F401, STM32F405, STM32F407, STM32F429, STM32F446, STM32F765, STM32F031, STM32F042, STM32F070, STM32F072, STM32G070, STM32G071, STM32G0B0, STM32G0B1, STM32G431, STM32G474, STM32H723, STM32H743, STM32H750, STM32L412, N32G452, N32G455.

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
| src/Kconfig | 066-firmware-abi |
| src/Makefile | 066-firmware-abi |
| src/adccmds.c | 070-pin-commands |
| src/ar100/Kconfig | 103-ar100-startup1 |
| src/ar100/Makefile | 103-ar100-startup1 |
| src/ar100/ar100.ld | 103-ar100-startup1 |
| src/ar100/gpio.c | 106-ar100-drivers1 |
| src/ar100/gpio.h | 106-ar100-drivers1 |
| src/ar100/internal.h | 103-ar100-startup1 |
| src/ar100/main.c | 103-ar100-startup1 |
| src/ar100/serial.c | 105-ar100-transport1 |
| src/ar100/serial.h | 105-ar100-transport1 |
| src/ar100/timer.c | 104-ar100-timers1 |
| src/ar100/timer.h | 104-ar100-timers1 |
| src/ar100/util.c | 106-ar100-drivers1 |
| src/ar100/util.h | 106-ar100-drivers1 |
| src/atsam/Kconfig | 112-atsam-startup1 |
| src/atsam/Makefile | 112-atsam-startup1 |
| src/atsam/adc.c | 117-atsam-drivers1 |
| src/atsam/chipid.c | 117-atsam-drivers1 |
| src/atsam/fdcan.c | 116-atsam-transport1 |
| src/atsam/gpio.c | 117-atsam-drivers1 |
| src/atsam/gpio.h | 117-atsam-drivers1 |
| src/atsam/hard_pwm.c | 114-atsam-timers1 |
| src/atsam/i2c.c | 115-atsam-buses1 |
| src/atsam/internal.h | 112-atsam-startup1 |
| src/atsam/main.c | 112-atsam-startup1 |
| src/atsam/sam3_usb.c | 116-atsam-transport1 |
| src/atsam/sam4_cache.c | 112-atsam-startup1 |
| src/atsam/sam4_usb.c | 116-atsam-transport1 |
| src/atsam/sam4e_afec.c | 117-atsam-drivers1 |
| src/atsam/sam4s_sysinit.c | 113-atsam-startup2 |
| src/atsam/same70_afec.h | 118-atsam-drivers2 |
| src/atsam/same70_i2c.h | 115-atsam-buses1 |
| src/atsam/same70_link.lds.S | 113-atsam-startup2 |
| src/atsam/same70_sysinit.c | 113-atsam-startup2 |
| src/atsam/same70_usb.h | 116-atsam-transport1 |
| src/atsam/serial.c | 116-atsam-transport1 |
| src/atsam/spi.c | 115-atsam-buses1 |
| src/atsamd/Kconfig | 120-atsamd-startup1 |
| src/atsamd/Makefile | 120-atsamd-startup1 |
| src/atsamd/adc.c | 125-atsamd-drivers1 |
| src/atsamd/chipid.c | 125-atsamd-drivers1 |
| src/atsamd/clock.c | 121-atsamd-timers1 |
| src/atsamd/fdcan.c | 124-atsamd-transport1 |
| src/atsamd/gpio.c | 125-atsamd-drivers1 |
| src/atsamd/gpio.h | 125-atsamd-drivers1 |
| src/atsamd/hard_pwm.c | 121-atsamd-timers1 |
| src/atsamd/i2c.c | 123-atsamd-buses1 |
| src/atsamd/internal.h | 120-atsamd-startup1 |
| src/atsamd/main.c | 120-atsamd-startup1 |
| src/atsamd/samc21_clock.c | 121-atsamd-timers1 |
| src/atsamd/samd51_clock.c | 121-atsamd-timers1 |
| src/atsamd/samd51_watchdog.c | 121-atsamd-timers1 |
| src/atsamd/sercom.c | 123-atsamd-buses1 |
| src/atsamd/serial.c | 124-atsamd-transport1 |
| src/atsamd/spi.c | 123-atsamd-buses1 |
| src/atsamd/timer.c | 122-atsamd-timers2 |
| src/atsamd/usbserial.c | 124-atsamd-transport1 |
| src/atsamd/watchdog.c | 122-atsamd-timers2 |
| src/avr/Kconfig | 097-avr-startup1 |
| src/avr/Makefile | 097-avr-startup1 |
| src/avr/adc.c | 101-avr-drivers1 |
| src/avr/gpio.c | 101-avr-drivers1 |
| src/avr/gpio.h | 101-avr-drivers1 |
| src/avr/hard_pwm.c | 098-avr-timers1 |
| src/avr/i2c.c | 099-avr-buses1 |
| src/avr/internal.h | 097-avr-startup1 |
| src/avr/irq.h | 098-avr-timers1 |
| src/avr/main.c | 097-avr-startup1 |
| src/avr/pgm.h | 101-avr-drivers1 |
| src/avr/serial.c | 100-avr-transport1 |
| src/avr/spi.c | 099-avr-buses1 |
| src/avr/timer.c | 098-avr-timers1 |
| src/avr/usbserial.c | 100-avr-transport1 |
| src/avr/watchdog.c | 098-avr-timers1 |
| src/basecmd.c | 067-command-codec |
| src/basecmd.h | 067-command-codec |
| src/buttons.c | 078-panel-io |
| src/byteorder.h | 066-firmware-abi |
| src/command.c | 067-command-codec |
| src/command.h | 067-command-codec |
| src/compiler.h | 066-firmware-abi |
| src/ctr.h | 066-firmware-abi |
| src/debugcmds.c | 067-command-codec |
| src/endstop.c | 069-trigger-timing |
| src/generic/alloc.c | 079-generic-runtime1 |
| src/generic/armcm_boot.c | 081-arm-startup1 |
| src/generic/armcm_boot.h | 081-arm-startup1 |
| src/generic/armcm_irq.c | 081-arm-startup1 |
| src/generic/armcm_link.lds.S | 081-arm-startup1 |
| src/generic/armcm_reset.c | 081-arm-startup1 |
| src/generic/armcm_reset.h | 082-arm-startup2 |
| src/generic/armcm_timer.c | 083-timer-irq |
| src/generic/armcm_timer.h | 083-timer-irq |
| src/generic/canbus.c | 084-can-framing |
| src/generic/canbus.h | 084-can-framing |
| src/generic/canserial.c | 084-can-framing |
| src/generic/canserial.h | 084-can-framing |
| src/generic/crc16_ccitt.c | 079-generic-runtime1 |
| src/generic/gpio.h | 079-generic-runtime1 |
| src/generic/io.h | 079-generic-runtime1 |
| src/generic/irq.h | 079-generic-runtime1 |
| src/generic/misc.h | 080-generic-runtime2 |
| src/generic/pgm.h | 080-generic-runtime2 |
| src/generic/serial_irq.c | 087-serial-irq |
| src/generic/serial_irq.h | 087-serial-irq |
| src/generic/timer_irq.c | 083-timer-irq |
| src/generic/timer_irq.h | 083-timer-irq |
| src/generic/usb_canbus.c | 085-usb-endpoints1 |
| src/generic/usb_cdc.c | 085-usb-endpoints1 |
| src/generic/usb_cdc.h | 085-usb-endpoints1 |
| src/generic/usb_cdc_ep.h | 085-usb-endpoints1 |
| src/generic/usbstd.h | 085-usb-endpoints1 |
| src/generic/usbstd_cdc.h | 086-usb-endpoints2 |
| src/gpiocmds.c | 070-pin-commands |
| src/hc32f460/Kconfig | 127-hc32f460-startup1 |
| src/hc32f460/Makefile | 127-hc32f460-startup1 |
| src/hc32f460/adc.c | 130-hc32f460-drivers1 |
| src/hc32f460/gpio.c | 130-hc32f460-drivers1 |
| src/hc32f460/gpio.h | 130-hc32f460-drivers1 |
| src/hc32f460/hard_pwm.c | 128-hc32f460-timers1 |
| src/hc32f460/internal.h | 127-hc32f460-startup1 |
| src/hc32f460/interrupts.c | 128-hc32f460-timers1 |
| src/hc32f460/main.c | 127-hc32f460-startup1 |
| src/hc32f460/serial.c | 129-hc32f460-transport1 |
| src/i2c_software.c | 072-i2c-commands |
| src/i2c_software.h | 072-i2c-commands |
| src/i2ccmds.c | 072-i2c-commands |
| src/i2ccmds.h | 072-i2c-commands |
| src/initial_pins.c | 070-pin-commands |
| src/initial_pins.h | 070-pin-commands |
| src/lcd_hd44780.c | 078-panel-io |
| src/lcd_st7920.c | 078-panel-io |
| src/linux/Kconfig | 091-linux-startup1 |
| src/linux/Makefile | 091-linux-startup1 |
| src/linux/analog.c | 095-linux-drivers1 |
| src/linux/console.c | 094-linux-transport1 |
| src/linux/gpio.c | 095-linux-drivers1 |
| src/linux/gpio.h | 095-linux-drivers1 |
| src/linux/hard_pwm.c | 092-linux-timers1 |
| src/linux/i2c.c | 093-linux-buses1 |
| src/linux/internal.h | 091-linux-startup1 |
| src/linux/main.c | 091-linux-startup1 |
| src/linux/pca9685.c | 095-linux-drivers1 |
| src/linux/sensor_ds18b20.c | 095-linux-drivers1 |
| src/linux/spidev.c | 093-linux-buses1 |
| src/linux/timer.c | 092-linux-timers1 |
| src/linux/watchdog.c | 092-linux-timers1 |
| src/lpc176x/Kconfig | 132-lpc176x-startup1 |
| src/lpc176x/Makefile | 132-lpc176x-startup1 |
| src/lpc176x/adc.c | 136-lpc176x-drivers1 |
| src/lpc176x/can.c | 135-lpc176x-transport1 |
| src/lpc176x/chipid.c | 136-lpc176x-drivers1 |
| src/lpc176x/gpio.c | 136-lpc176x-drivers1 |
| src/lpc176x/gpio.h | 136-lpc176x-drivers1 |
| src/lpc176x/hard_pwm.c | 133-lpc176x-timers1 |
| src/lpc176x/i2c.c | 134-lpc176x-buses1 |
| src/lpc176x/internal.h | 132-lpc176x-startup1 |
| src/lpc176x/main.c | 132-lpc176x-startup1 |
| src/lpc176x/serial.c | 135-lpc176x-transport1 |
| src/lpc176x/spi.c | 134-lpc176x-buses1 |
| src/lpc176x/usb_cdc_ep.h | 135-lpc176x-transport1 |
| src/lpc176x/usbserial.c | 135-lpc176x-transport1 |
| src/neopixel.c | 078-panel-io |
| src/pru/Kconfig | 108-pru-startup1 |
| src/pru/Makefile | 108-pru-startup1 |
| src/pru/adc.c | 109-pru-drivers1 |
| src/pru/gpio.c | 109-pru-drivers1 |
| src/pru/gpio.h | 109-pru-drivers1 |
| src/pru/intc_map_0.h | 109-pru-drivers1 |
| src/pru/internal.h | 108-pru-startup1 |
| src/pru/main.c | 108-pru-startup1 |
| src/pru/pru.lds | 108-pru-startup1 |
| src/pru/pru0.c | 109-pru-drivers1 |
| src/pru/resource_table.h | 110-pru-drivers2 |
| src/pulse_counter.c | 078-panel-io |
| src/pwmcmds.c | 070-pin-commands |
| src/rp2040/Kconfig | 138-rp2040-startup1 |
| src/rp2040/Makefile | 138-rp2040-startup1 |
| src/rp2040/adc.c | 143-rp2040-drivers1 |
| src/rp2040/bootrom.c | 138-rp2040-startup1 |
| src/rp2040/can.c | 142-rp2040-transport1 |
| src/rp2040/chipid.c | 143-rp2040-drivers1 |
| src/rp2040/gpio.c | 143-rp2040-drivers1 |
| src/rp2040/gpio.h | 143-rp2040-drivers1 |
| src/rp2040/hard_pwm.c | 140-rp2040-timers1 |
| src/rp2040/i2c.c | 141-rp2040-buses1 |
| src/rp2040/internal.h | 138-rp2040-startup1 |
| src/rp2040/main.c | 138-rp2040-startup1 |
| src/rp2040/rp2350_bootrom.c | 139-rp2040-startup2 |
| src/rp2040/rpxxxx_link.lds.S | 139-rp2040-startup2 |
| src/rp2040/serial.c | 142-rp2040-transport1 |
| src/rp2040/spi.c | 141-rp2040-buses1 |
| src/rp2040/timer.c | 140-rp2040-timers1 |
| src/rp2040/usbserial.c | 142-rp2040-transport1 |
| src/rp2040/watchdog.c | 140-rp2040-timers1 |
| src/sched.c | 068-scheduler |
| src/sched.h | 068-scheduler |
| src/sdiocmds.c | 073-sd-and-uart |
| src/sdiocmds.h | 073-sd-and-uart |
| src/sensor_ads1220.c | 075-sensor-sampling1 |
| src/sensor_ads131m0x.c | 075-sensor-sampling1 |
| src/sensor_adxl345.c | 075-sensor-sampling1 |
| src/sensor_angle.c | 075-sensor-sampling1 |
| src/sensor_bmi160.c | 075-sensor-sampling1 |
| src/sensor_bulk.c | 074-sensor-buffers |
| src/sensor_bulk.h | 074-sensor-buffers |
| src/sensor_cs1237.c | 076-sensor-sampling2 |
| src/sensor_hx71x.c | 076-sensor-sampling2 |
| src/sensor_icm20948.c | 076-sensor-sampling2 |
| src/sensor_ldc1612.c | 076-sensor-sampling2 |
| src/sensor_lis2dw.c | 076-sensor-sampling2 |
| src/sensor_mpu9250.c | 077-sensor-sampling3 |
| src/simulator/Kconfig | 088-host-simulator1 |
| src/simulator/Makefile | 088-host-simulator1 |
| src/simulator/gpio.c | 088-host-simulator1 |
| src/simulator/main.c | 088-host-simulator1 |
| src/simulator/serial.c | 088-host-simulator1 |
| src/simulator/timer.c | 089-host-simulator2 |
| src/sos_filter.c | 074-sensor-buffers |
| src/sos_filter.h | 074-sensor-buffers |
| src/spi_software.c | 071-spi-commands |
| src/spi_software.h | 071-spi-commands |
| src/spicmds.c | 071-spi-commands |
| src/spicmds.h | 071-spi-commands |
| src/stepper.c | 068-scheduler |
| src/stepper.h | 068-scheduler |
| src/stm32/Kconfig | 145-stm32-startup1 |
| src/stm32/Makefile | 145-stm32-startup1 |
| src/stm32/adc.c | 153-stm32-drivers1 |
| src/stm32/can.c | 151-stm32-transport1 |
| src/stm32/chipid.c | 153-stm32-drivers1 |
| src/stm32/clockline.c | 148-stm32-timers1 |
| src/stm32/dfu_reboot.c | 145-stm32-startup1 |
| src/stm32/fdcan.c | 151-stm32-transport1 |
| src/stm32/gpio.c | 153-stm32-drivers1 |
| src/stm32/gpio.h | 153-stm32-drivers1 |
| src/stm32/gpioperiph.c | 153-stm32-drivers1 |
| src/stm32/hard_pwm.c | 148-stm32-timers1 |
| src/stm32/i2c.c | 149-stm32-buses1 |
| src/stm32/internal.h | 145-stm32-startup1 |
| src/stm32/n32g45x_adc.c | 154-stm32-drivers2 |
| src/stm32/sdio.c | 149-stm32-buses1 |
| src/stm32/sdio.h | 149-stm32-buses1 |
| src/stm32/serial.c | 151-stm32-transport1 |
| src/stm32/spi.c | 149-stm32-buses1 |
| src/stm32/stm32f0.c | 145-stm32-startup1 |
| src/stm32/stm32f0_adc.c | 154-stm32-drivers2 |
| src/stm32/stm32f0_i2c.c | 149-stm32-buses1 |
| src/stm32/stm32f0_serial.c | 151-stm32-transport1 |
| src/stm32/stm32f0_timer.c | 148-stm32-timers1 |
| src/stm32/stm32f1.c | 146-stm32-startup2 |
| src/stm32/stm32f4.c | 146-stm32-startup2 |
| src/stm32/stm32f7.c | 146-stm32-startup2 |
| src/stm32/stm32g0.c | 146-stm32-startup2 |
| src/stm32/stm32g4.c | 146-stm32-startup2 |
| src/stm32/stm32h7.c | 147-stm32-startup3 |
| src/stm32/stm32h7_adc.c | 154-stm32-drivers2 |
| src/stm32/stm32h7_gpio.c | 154-stm32-drivers2 |
| src/stm32/stm32h7_spi.c | 150-stm32-buses2 |
| src/stm32/stm32l4.c | 147-stm32-startup3 |
| src/stm32/usbfs.c | 151-stm32-transport1 |
| src/stm32/usbotg.c | 152-stm32-transport2 |
| src/stm32/watchdog.c | 148-stm32-timers1 |
| src/thermocouple.c | 077-sensor-sampling3 |
| src/tmcuart.c | 073-sd-and-uart |
| src/trigger_analog.c | 069-trigger-timing |
| src/trigger_analog.h | 069-trigger-timing |
| src/trsync.c | 069-trigger-timing |
| src/trsync.h | 069-trigger-timing |

## Local prerequisites

Every Kconfig variant inherits its family rows, including configurations
without a test/configs sample. The owner supplies all missing tools locally.
002 needs the entire upstream reference matrix before capture is complete.

| Check | Requires | Result | First item | Owner action |
| --- | --- | --- | --- | --- |
| Syntax, index and unit tests | Python 3.14.11 standard library, git, GNU make | PASS, 218 sources and 10 tests | 002-capture | Keep the legacy Python 2 stepstats.py outside the Python 3 check |
| run and smoke | Python 3.14.11 standard library | PASS, identify length 8 and corrupt frame rejected | 002-capture | Keep the packet fixture |
| Tracked snapshot and whitespace | git, Bash, find, xargs, python3 | PASS | 002-capture | Keep upstream checks |
| Helper object | cc | PASS klippy/chelper/trapq.c | 002-capture | Keep host compiler |
| ARM object | arm-none-eabi-gcc | PASS src/generic/crc16_ccitt.c | 002-capture | Keep ARM compiler |
| ARM firmware, size, division and dictionaries | ARM GNU toolchain including cpp, readelf, objdump and size, g++ for RP, python3 | PASS all 31 ARM fixtures | 002-capture | Keep matching cross tools |
| Seven AVR configurations | avr-gcc and AVR binutils | BLOCKED at90usb1286, atmega1280, atmega1284p, atmega2560, atmega328, atmega644p and lgt8f328p dictionaries | 002-capture | Supply AVR compiler, libc and binutils |
| PRU | pru-gcc and PRU binutils | BLOCKED pru.dict | 002-capture | Supply PRU tools on PATH or in ci_build/pru-elf/bin |
| AR100 | or1k-elf-gcc and OR1K binutils | BLOCKED ar100.dict | 002-capture | Supply OR1K tools on PATH or in ci_build/or1k-elf/bin |
| Host simulator and linuxprocess | Native GNU compiler, objcopy, readelf, Linux headers and libraries for linuxprocess | BLOCKED both dictionaries, missing native objcopy and readelf on macOS | 002-capture | Provide compatible native tools and Linux build environment |
| Klippy imports | ci_build/python-env/bin/python and ci_build/python2-env/bin/python with scripts/klippy-requirements.txt | BLOCKED both environments absent | 002-capture | Prepare Python 3 and Python 2 environments including greenlet, pyserial, python-can, Jinja2 and remaining pins |
| Upstream batch | Both import checks, scripts/tests-requirements.txt and fresh dictionaries per MCU | BLOCKED 38 test files per interpreter | 002-capture | Supply SciPy and restore the missing toolchains before full replay |
| Candidate adapter | cargo 1.93.1 and rustc 1.93.1 | Versions only, no Rust build | 004-harness | Run cargo test --offline when the crate exists |

### Reading the reports

Run make ci-fast before committing. Use make run for the in-memory identify
exchange and make smoke for its corruption check. The broad goals share one
check list. On this macOS checkout, make ci reported 135 passes, zero failures
and 122 blocks. Of 42 builds, 31 produced fresh dictionaries and passed size
and division checks. The other 11 blocked their own build, dictionary, size
and division checks (44 blocks). Two unavailable interpreters blocked both
imports and 38 batch files per interpreter (78 blocks). A missing dictionary
also blocks any file using it, including secondary MCUs.

Only make ci tolerates blocks alongside passes. Any failure makes both broad
goals fail. Use make ci-full for complete evidence before replacement.
The version probes for cargo and rustc establish availability only.
