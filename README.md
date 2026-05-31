# Terminal-Display

Plays `.mp4` video files as ASCII art directly in your terminal. Converts each frame to grayscale ASCII characters, scaled to fit your current terminal size.

## Features

- Plays any `.mp4` file as real-time ASCII art
- Auto-scales to terminal dimensions
- Optional pre-loading mode for smoother playback
- Frame caching with pickle for faster replays

## Requirements

- Python 3.8+
- opencv-python

## Installation

```bash
git clone https://github.com/chrisguzun/Terminal-Display.git
cd Terminal-Display
pip install -r requirements.txt
```

## Usage

1. Place one or more `.mp4` files inside the `media/` folder.
2. Run the script:

```bash
python terminalDisplay.py
```

3. The program lists all available videos. Type a video name (without `.mp4`) and press Enter to play.

### Special commands

| Input | Action |
|---|---|
| `preLoad` | Toggle pre-loading all frames before playback (smoother) |
| `useCache` | Toggle caching pre-loaded frames to disk |
| `deleteCache` | Clear the frame cache |
| *(empty Enter)* | Exit the program |

> **Tip:** Use a small terminal font and maximize your window for the best visual quality. The `preLoad` option greatly improves playback smoothness at the cost of startup time.
