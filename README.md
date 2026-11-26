# Link Monitor Simulation (practice task)

A small Python practice task I wrote to show the idea of link monitoring for a network report. It is a simulation, not a production tool.

## What it actually does
- Prints a "connecting to router 10.10.10.1" message (no real connection is made).
- Uses a hard-coded sample of `show ip interface brief` output.
- Checks whether the word "down" appears in that text and prints either a link-failure alert or "all links are UP".

## What it does not do
- It does not use SSH, Netmiko or any real device.
- It does not change any configuration or routing.

It supports the design in this repo: https://github.com/mahmoud-awad-it/multi-site-network-design (where the planned Netmiko-based logic is described).

Run: `python link_monitor_simulation.py`

Author: Mahmoud Awad El Shahat, Egypt.

Contact: awadmahmoud5040@gmail.com | https://linkedin.com/in/mahmoudawadelshahat
