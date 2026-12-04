# MPC port (work in progress)
Source VST3 base: 0aa20a4f0584c674065bb191b45b73d97df5772d. Official SDK pin: c2a720c87dd68cec2d95fe0382099f9b279c3707.
The adapter includes the original src/Dsp.h unchanged. All 11 normalized parameters and 14 circuit profiles are exposed; host tempo and PPQ are mapped, with variable audio blocks and in-place processing.
Build both ARM targets; exact One Gen2 identification and hardware loading remain unverified. Requires MPC OS 3.10.1+ and External Plugin Support.
GUI: first functional skin specification uses custom generated panel and knob filmstrip derived from the Windows Editor.cpp drawing geometry. It uses the SDK grid; not yet a pixel-faithful skin. Dynamic model accent, conditional Rate/Division mapping, inactive Color control, footswitch and LED still require custom TUI implementation and hardware verification.
CI builds the official SDK package and runs existing DSP tests. No claim of successful build until CI results exist.
