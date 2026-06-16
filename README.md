# Yuexinmiao Longan Nano Demo

A tiny Longan Nano firmware that plays `pd-image.gif` as a centered RGB565
animation on the LCD.

## Requirements

- Python 3 with Pillow
- PlatformIO Core
- Longan Nano in DFU mode

Install the Python tools:

```bash
python3 -m pip install pillow platformio
```

If `platformio` is not found after installation, try:

```bash
python3 -m platformio --version
```

## Build From Scratch

Regenerate the frame data from the GIF:

```bash
python3 tools/gif_to_rgb565.py
```

Build the firmware:

```bash
platformio run
```

If your PlatformIO command is not on `PATH`, use:

```bash
python3 -m platformio run
```

The output firmware is:

```text
.pio/build/sipeed-longan-nano/firmware.bin
```

## Flash

Enter DFU mode: hold `BOOT0`, press and release `RESET`, then release `BOOT0`.

Flash the firmware:

```bash
./dfu-util -a 0 --dfuse-address 0x08000000:leave -D .pio/build/sipeed-longan-nano/firmware.bin
```

If USB permission is denied:

```bash
sudo ./dfu-util -a 0 --dfuse-address 0x08000000:leave -D .pio/build/sipeed-longan-nano/firmware.bin
```
