# Smart City Traffic Light Simulator

A futuristic traffic-light simulation built with **Python** and **Tkinter**. The project demonstrates a graphical user interface (GUI), timed traffic-light phases, countdown updates, and basic event-driven programming.

## Preview

Add a screenshot or short GIF of the running application to the `screenshots/` folder, then update this section. For example:

```md
![Smart City Traffic Light Simulator](screenshots/traffic-simulator.png)
```

## Features

- Futuristic Smart City-inspired interface.
- Custom traffic-light housing and LED glow effects drawn with a Tkinter Canvas.
- Three traffic-light phases:
  - **Green — 15 seconds:** GO
  - **Yellow — 5 seconds:** PREPARE TO STOP
  - **Red — 10 seconds:** STOP
- 30-second countdown shown on the interface.
- System status messages for each phase.
- Start and restart controls.
- No third-party Python packages required.

## Built With

- Python 3
- Tkinter (Python's standard GUI library)

## Getting Started

### 1. Install Python

Install Python 3 from the [official Python website](https://www.python.org/downloads/). On Windows, select the option to add Python to PATH during installation.

Tkinter is usually included with the standard Python installation. On some Linux distributions, it may need to be installed separately through the system package manager.

### 2. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/smart-city-traffic-simulator.git
cd smart-city-traffic-simulator
```

Replace `YOUR-USERNAME` with your GitHub username.

### 3. Run the application

From the project root, run:

```bash
python src/smart_city_traffic_simulator.py
```

On some systems, the command may be:

```bash
python3 src/smart_city_traffic_simulator.py
```

A desktop window should open with the simulator.

## How It Works

The application uses Tkinter to create the window, labels, buttons, and Canvas drawing. The `traffic_sequence()` function determines which phase should be active based on elapsed time. Tkinter's `after()` method schedules the next countdown update without freezing the interface.

The sequence runs as follows:

| Phase | Duration | Display message |
|---|---:|---|
| Green | 15 seconds | GO |
| Yellow | 5 seconds | PREPARE TO STOP |
| Red | 10 seconds | STOP |
| **Total** | **30 seconds** | Simulation completed |

This is an educational desktop simulation. It is not connected to real traffic infrastructure and must not be used to control real traffic.

## Project Structure

```text
smart-city-traffic-simulator/
├── src/
│   └── smart_city_traffic_simulator.py
├── screenshots/
│   └── (add your application screenshots here)
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Future Improvements

Ideas for future versions:

- Add pedestrian crossing signals.
- Allow users to adjust phase durations.
- Add multiple intersections.
- Keep a record of completed simulation cycles.
- Improve accessibility and window resizing.

## Author

Created as a Python learning project to practise GUI development, functions, conditional logic, dictionaries, loops, and event scheduling.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
