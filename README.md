# Linux Agent

A Linux desktop application that allows an LLM Agent to interact with your desktop by taking screenshots and reading clipboard content via a global hotkey.

## Features

- **Global Hotkey Activation**: Press `Ctrl+Shift+A` to instantly activate the agent
- **Screenshot Capture**: Automatically captures your current screen when activated
- **Clipboard Reading**: Reads and displays your current clipboard content
- **Chat Interface**: Clean, user-friendly chat window for interacting with the AI agent
- **Privacy Focused**: All data stays local on your machine
- **Easy Installation**: Simple installation and setup process

## Screenshots

When activated, Linux Agent opens a chat window showing:
- **Screenshot Preview**: Visual preview of your captured screen
- **Clipboard Content**: Text content from your clipboard
- **Chat Interface**: Area to communicate with the AI agent

## Requirements

- **Operating System**: Linux (tested on Ubuntu 20.04+, should work on most distributions)
- **Python**: 3.8 or later
- **Display Server**: X11 (Wayland support may vary)
- **Desktop Environment**: Any (GNOME, KDE, XFCE, etc.)

### System Dependencies

The application requires access to:
- X11 display for screenshots and global hotkeys
- Clipboard access
- GUI toolkit support (tkinter)

Most Linux distributions include these by default.

## Installation

### Quick Install

1. Clone or download this repository
2. Run the installation script:

```bash
chmod +x install.sh
./install.sh
```

The installer will:
- Create a Python virtual environment
- Install all required dependencies
- Create a desktop entry for easy launching
- Set up the application structure

### Manual Installation

If you prefer to install manually:

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the application
python3 main.py
```

## Usage

### Starting the Application

1. **From Applications Menu**: Search for "Linux Agent" and click to launch
2. **From Terminal**: Run the installed command or `python3 main.py`

### Using the Agent

1. **Activate**: Press `Ctrl+Shift+A` anywhere on your desktop
2. **Automatic Capture**: The agent will capture your screen and clipboard
3. **Chat**: Use the chat interface to give instructions to the AI
4. **Context Aware**: The AI can see what you see and knows your clipboard content

### Global Hotkey

The default hotkey is `Ctrl+Shift+A`. This combination will:
- Take a screenshot of your entire desktop
- Read your current clipboard content
- Open the chat interface window

## Configuration

### Changing the Hotkey

Currently, the hotkey is hardcoded as `Ctrl+Shift+A`. To change it:

1. Open `main.py`
2. Find the line: `self.hotkey = {keyboard.Key.ctrl, keyboard.Key.shift, keyboard.KeyCode.from_char('a')}`
3. Modify the key combination as needed
4. Restart the application

### Data Storage

The application stores data in `~/.linux-agent/`:
- `screenshots/`: Captured screenshots
- Configuration files (future versions)

## Integrating with LLM APIs

The current implementation includes a placeholder for AI responses. To integrate with your preferred LLM:

1. **OpenAI API**: Add OpenAI API calls in the `send_message()` method
2. **Local Models**: Integrate with local LLM servers (Ollama, etc.)
3. **Other APIs**: Integrate with Claude, Gemini, or other LLM services

Example integration points in `main.py`:
- `send_message()`: Where user input is processed
- `self.screenshot_path`: Path to the current screenshot
- `self.clipboard_content`: Current clipboard text

## Security and Privacy

- **Local Processing**: Screenshots and clipboard data stay on your machine
- **No Network**: Base application doesn't send data anywhere
- **User Control**: You control when the agent is activated
- **Temporary Storage**: Screenshots can be automatically cleaned up

## Troubleshooting

### Common Issues

1. **Hotkey Not Working**
   - Ensure you're running in a graphical session
   - Check if other applications are using the same hotkey
   - Try running from terminal to see error messages

2. **Screenshot Permission Denied**
   - Ensure your user has X11 access
   - Some security-focused distributions may require additional permissions

3. **Dependencies Missing**
   - Run `pip install -r requirements.txt` to ensure all dependencies are installed
   - On some systems, you might need to install tkinter separately: `sudo apt-get install python3-tk`

### System-Specific Notes

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk python3-dev
```

**Fedora/RHEL:**
```bash
sudo dnf install python3-tkinter python3-devel
```

**Arch Linux:**
```bash
sudo pacman -S tk python
```

## Development

### Project Structure

```
linux-agent/
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── setup.py            # Package setup
├── install.sh          # Installation script
├── uninstall.sh        # Uninstall script
└── README.md           # This file
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test on your Linux system
5. Submit a pull request

## Uninstalling

To remove Linux Agent:

```bash
./uninstall.sh
```

This will:
- Remove the Python virtual environment
- Delete the desktop entry
- Optionally remove application data

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Changelog

### Version 1.0.0
- Initial release
- Global hotkey support (Ctrl+Shift+A)
- Screenshot capture
- Clipboard reading
- Basic chat interface
- Linux installation support

## Roadmap

- [ ] Configurable hotkeys through GUI
- [ ] Multiple LLM provider integration
- [ ] System tray icon
- [ ] Screenshot annotation tools
- [ ] Automatic cleanup of old screenshots
- [ ] Configuration file support
- [ ] Wayland support improvements
- [ ] Package for major Linux distributions

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Run from terminal to see detailed error messages
3. Open an issue on GitHub with system information and error logs

## Acknowledgments

- Built with Python and tkinter for cross-Linux compatibility
- Uses pynput for global hotkey detection
- MSS library for efficient screenshot capture
- PIL/Pillow for image processing