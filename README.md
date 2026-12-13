# Garden irrigation

Six-zone irrigation controller for Home Assistant: a NodeMCU (ESP8266) drives a 6-relay board that
switches 12 V solenoid valves. It runs [ESPHome](https://esphome.io/).

![Wiring diagram](docs/wiring.png)

Vector file: [`docs/wiring.svg`](docs/wiring.svg). The layout follows the style of the assembly
diagrams by [Survival Hacking](https://github.com/SurvivalHacking).

## Parts

| Qty | Part |
|---|---|
| 1 | NodeMCU (ESP8266) |
| 1 | 6-channel relay board, **active high** |
| 5 (+1 spare) | 12 V DC solenoid valves |
| 1 | 12 V DC supply for the valves |
| 1 | isolated AC-DC module, 85-265 V AC to 5 V 700 mA, for the board and the relays |
| 6 | 1N4007 diodes, one across each valve (suggested) |
| 1 | T500 mA fuse on the live wire of the 5 V module (suggested) |

## Wiring

| NodeMCU | Goes to |
|---|---|
| D1, D2, D5, D6, D7, D8 | relay IN1 to IN6 |
| VIN | supply +5 V, relay board VCC |
| GND | supply GND, relay board GND |

Valves: +12 V to the COM terminal of every relay, NO terminal to the valve, other wire of the valve
to 12 V minus.

**The relay board must be active high.** D8 (GPIO15) has to be low when the ESP8266 starts: with an
active-low board the relay input pulls it high and the board does not boot.

The 5 V module is small for six relays: each coil takes some 70 mA. Open one or two zones at a time,
or use a bigger supply.

## Mains voltage

The supply modules are connected to 230 V. Unplug before touching them, use a closed box suited to
where it is installed, keep mains wires away from the low-voltage side, and have it done by someone
qualified.

## Firmware

[`esphome/garden-irrigation.yaml`](esphome/garden-irrigation.yaml):

- six switches, all off after a restart;
- each zone switches itself off after `max_run` (60 minutes), even without Home Assistant;
- encrypted API; password for the web page, the updates over WiFi and the fallback hotspot.

Copy `secrets.yaml.example` to `secrets.yaml`, fill it in and install with ESPHome.

## Status

The same configuration, with Italian names, was installed over WiFi on 13 December 2026: it connects to
Home Assistant and the web page asks for the password. **Relays, valves and the 60-minute timer have
not been tested**, and this English copy has not been compiled.

## License

Diagram and documentation: [CERN-OHL-P-2.0](LICENSE). Code: [MIT](esphome/LICENSE).

More devices: [esphome-projects](https://github.com/Boogs77/esphome-projects).
