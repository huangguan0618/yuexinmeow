# Yuexinmiao Longan Nano Demo

This is a separate toy firmware demo for Longan Nano. It plays `pd-image.gif`
as a centered frame animation and does not share project files with the school
Snake firmware.

## Build

```bash
cd /home/Huang/Documents/courses/CS110/lab_collection/lab11_lab12_project4/yuexinmiao-demo
~/.platformio/penv/bin/platformio run
```

The firmware is generated at:

```text
.pio/build/sipeed-longan-nano/firmware.bin
```

## Flash

Put the board into DFU mode first, then run from this folder:

```bash
./dfu-util -a 0 --dfuse-address 0x08000000:leave -D .pio/build/sipeed-longan-nano/firmware.bin
```

If USB permission is denied:

```bash
sudo ./dfu-util -a 0 --dfuse-address 0x08000000:leave -D .pio/build/sipeed-longan-nano/firmware.bin
```

## Regenerate Frames

If `pd-image.gif` changes, regenerate the frame header with:

```bash
python3 tools/gif_to_rgb565.py
```
