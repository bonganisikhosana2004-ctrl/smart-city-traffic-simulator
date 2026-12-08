
import tkinter as tk

# ==========================================
# FUTURISTIC SMART CITY TRAFFIC SIMULATOR
# ==========================================

window = tk.Tk()
window.title("Smart City | Traffic Management System")
window.geometry("550x850")
window.configure(bg="#080F19")
window.resizable(False, False)

# ==========================================
# COLOUR PALETTE
# ==========================================

BG = "#080F19"
PANEL = "#101D2B"
CYAN = "#00D9FF"
METAL = "#263B4D"
LIGHT_OFF = "#151F29"

# ==========================================
# SIMULATION SETTINGS
# ==========================================

total_duration = 30
remaining_time = total_duration

green_duration = 15
yellow_duration = 5
red_duration = 10

simulation_job = None
active_colour = None

# ==========================================
# HEADER
# ==========================================

tk.Label(
    window,
    text="SMART CITY",
    font=("Arial", 25, "bold"),
    fg=CYAN,
    bg=BG
).pack(pady=(20, 0))

tk.Label(
    window,
    text="INTELLIGENT TRAFFIC MANAGEMENT SYSTEM",
    font=("Arial", 9, "bold"),
    fg="#8299AC",
    bg=BG
).pack(pady=5)

# ==========================================
# TRAFFIC LIGHT CANVAS
# ==========================================

canvas = tk.Canvas(
    window,
    width=450,
    height=460,
    bg=BG,
    highlightthickness=0
)

canvas.pack(pady=5)

# Ground shadow
canvas.create_oval(
    125, 425, 325, 455,
    fill="#03070B",
    outline=""
)

# ==========================================
# SUPPORTING POLE
# ==========================================

canvas.create_rectangle(
    205, 340, 245, 430,
    fill="#263C4D",
    outline="#7596AB",
    width=2
)

canvas.create_rectangle(
    213, 340, 225, 425,
    fill="#A5B9C7",
    outline=""
)

canvas.create_line(
    240, 345, 240, 420,
    fill="#101E2B",
    width=3
)

# Base
canvas.create_polygon(
    160, 425,
    290, 425,
    315, 445,
    135, 445,
    fill="#263B4D",
    outline=CYAN,
    width=2
)

# ==========================================
# 3D TRAFFIC LIGHT HOUSING
# ==========================================

# Back shadow
canvas.create_rectangle(
    125, 35, 325, 380,
    fill="#02060A",
    outline=""
)

# Right-side depth
canvas.create_polygon(
    290, 45,
    325, 65,
    325, 380,
    290, 360,
    fill="#142637",
    outline="#00A6CF",
    width=2
)

# Main body
canvas.create_rectangle(
    125, 35, 290, 360,
    fill="#182A3A",
    outline="#6B899D",
    width=3
)

# Front metallic panel
canvas.create_rectangle(
    133, 43, 280, 352,
    fill="#101C28",
    outline="#30495C",
    width=2
)

# Metallic highlights
canvas.create_line(
    132, 45, 132, 350,
    fill="#A0B8C8",
    width=3
)

canvas.create_line(
    278, 45, 278, 350,
    fill="#304C60",
    width=3
)

# Top metallic cap
canvas.create_polygon(
    125, 35,
    145, 17,
    305, 17,
    290, 35,
    fill="#38556A",
    outline="#8CAFC2",
    width=2
)

# Top blue accent
canvas.create_line(
    145, 25, 295, 25,
    fill=CYAN,
    width=2
)

# Bottom metallic edge
canvas.create_line(
    130, 360, 290, 360,
    fill="#7796AA",
    width=3
)

# ==========================================
# LED LENS CREATION
# ==========================================

def create_light(y, colour):

    # Outer metallic ring
    canvas.create_oval(
        166, y,
        252, y + 86,
        fill="#263B4C",
        outline="#91AABC",
        width=3
    )

    # Inner dark lens
    canvas.create_oval(
        174, y + 8,
        244, y + 78,
        fill=LIGHT_OFF,
        outline="#536C7D",
        width=3
    )

    # LED glow layers
    glow1 = canvas.create_oval(
        179, y + 13,
        239, y + 73,
        fill=LIGHT_OFF,
        outline=""
    )

    glow2 = canvas.create_oval(
        184, y + 18,
        234, y + 68,
        fill=LIGHT_OFF,
        outline=""
    )

    # Main LED surface
    lens = canvas.create_oval(
        190, y + 24,
        228, y + 62,
        fill=LIGHT_OFF,
        outline="#405565",
        width=2
    )

    # Glass reflection
    canvas.create_arc(
        182, y + 13,
        238, y + 65,
        start=35,
        extent=100,
        style="arc",
        outline="#91AABC",
        width=2
    )

    # Reflection spot
    canvas.create_oval(
        190, y + 19,
        202, y + 25,
        fill="#8CA4B3",
        outline=""
    )

    return {
        "lens": lens,
        "glow1": glow1,
        "glow2": glow2,
        "colour": colour
    }


# Create LED lights
red_light = create_light(65, "#FF2638")
yellow_light = create_light(175, "#FFD43B")
green_light = create_light(285, "#00F58A")

lights = {
    "RED": red_light,
    "YELLOW": yellow_light,
    "GREEN": green_light
}

# ==========================================
# DIGITAL DISPLAY
# ==========================================

canvas.create_rectangle(
    155, 375,
    265, 410,
    fill="#06131E",
    outline=CYAN,
    width=2
)

digital_display = canvas.create_text(
    210, 393,
    text="30",
    font=("Arial", 20, "bold"),
    fill=CYAN
)

# ==========================================
# LED CONTROL AND GLOW
# ==========================================

def change_light(colour, message):

    global active_colour

    active_colour = colour

    # Switch off all lights
    for light in lights.values():

        canvas.itemconfig(
            light["lens"],
            fill=LIGHT_OFF
        )

        canvas.itemconfig(
            light["glow1"],
            fill=LIGHT_OFF
        )

        canvas.itemconfig(
            light["glow2"],
            fill=LIGHT_OFF
        )

    # Activate selected LED
    selected = lights[colour]

    canvas.itemconfig(
        selected["glow1"],
        fill=colour_values[colour]["glow"]
    )

    canvas.itemconfig(
        selected["glow2"],
        fill=colour_values[colour]["middle"]
    )

    canvas.itemconfig(
        selected["lens"],
        fill=colour_values[colour]["main"]
    )

    message_label.config(text=message)


colour_values = {
    "RED": {
        "glow": "#57131D",
        "middle": "#A51D2A",
        "main": "#FF2638"
    },

    "YELLOW": {
        "glow": "#594716",
        "middle": "#A98518",
        "main": "#FFD43B"
    },

    "GREEN": {
        "glow": "#104B34",
        "middle": "#087C4A",
        "main": "#00F58A"
    }
}

# ==========================================
# CONTROL DASHBOARD
# ==========================================

dashboard = tk.Frame(
    window,
    bg=PANEL,
    padx=20,
    pady=15
)

dashboard.pack(
    fill="x",
    padx=35,
    pady=10
)

tk.Label(
    dashboard,
    text="SYSTEM MONITOR",
    font=("Arial", 12, "bold"),
    fg=CYAN,
    bg=PANEL
).pack()

status_label = tk.Label(
    dashboard,
    text="SYSTEM STATUS: STANDBY",
    font=("Arial", 11, "bold"),
    fg="#A9C1D3",
    bg=PANEL
)

status_label.pack(pady=8)

message_label = tk.Label(
    dashboard,
    text="Press START to begin",
    font=("Arial", 16, "bold"),
    fg="white",
    bg=PANEL
)

message_label.pack(pady=5)

timer_label = tk.Label(
    dashboard,
    text="TIME REMAINING: 30 SECONDS",
    font=("Arial", 11, "bold"),
    fg=CYAN,
    bg=PANEL
)

timer_label.pack(pady=8)

# ==========================================
# TRAFFIC SEQUENCE
# ==========================================

def traffic_sequence():

    global remaining_time, simulation_job

    if remaining_time <= 0:

        message_label.config(
            text="SIMULATION COMPLETED!"
        )

        timer_label.config(
            text="TIME REMAINING: 0 SECONDS"
        )

        status_label.config(
            text="SYSTEM STATUS: COMPLETED"
        )

        start_button.config(state="normal")
        start_again_button.config(state="normal")

        canvas.itemconfig(digital_display, text="00")

        simulation_job = None

        return

    elapsed_time = total_duration - remaining_time

    if elapsed_time < green_duration:

        change_light("GREEN", "GO")

        status_label.config(
            text="SYSTEM STATUS: TRAFFIC MOVING"
        )

    elif elapsed_time < green_duration + yellow_duration:

        change_light("YELLOW", "PREPARE TO STOP")

        status_label.config(
            text="SYSTEM STATUS: CAUTION"
        )

    else:

        change_light("RED", "STOP")

        status_label.config(
            text="SYSTEM STATUS: TRAFFIC STOPPED"
        )

    timer_label.config(
        text=f"TIME REMAINING: {remaining_time} SECONDS"
    )

    canvas.itemconfig(
        digital_display,
        text=f"{remaining_time:02d}"
    )

    remaining_time -= 1

    simulation_job = window.after(
        1000,
        traffic_sequence
    )


# ==========================================
# START SIMULATION
# ==========================================

def start_simulation():

    global remaining_time

    remaining_time = total_duration

    start_button.config(state="disabled")
    start_again_button.config(state="disabled")

    traffic_sequence()


# ==========================================
# RESTART SIMULATION
# ==========================================

def start_again():

    global remaining_time

    remaining_time = total_duration

    start_again_button.config(state="disabled")
    start_button.config(state="disabled")

    message_label.config(
        text="RESTARTING SYSTEM..."
    )

    traffic_sequence()


# ==========================================
# BUTTONS
# ==========================================

button_frame = tk.Frame(
    window,
    bg=BG
)

button_frame.pack(pady=10)

start_button = tk.Button(
    button_frame,
    text="▶ START SIMULATION",
    font=("Arial", 11, "bold"),
    bg="#007C91",
    fg="white",
    activebackground=CYAN,
    activeforeground="#06131E",
    padx=22,
    pady=12,
    relief="flat",
    cursor="hand2",
    command=start_simulation
)

start_button.pack(pady=7)

start_again_button = tk.Button(
    button_frame,
    text="↻ RESTART SIMULATION",
    font=("Arial", 11, "bold"),
    bg="#263B4C",
    fg="white",
    activebackground="#405B70",
    activeforeground="white",
    padx=22,
    pady=12,
    relief="flat",
    cursor="hand2",
    state="disabled",
    command=start_again
)

start_again_button.pack(pady=5)

# ==========================================
# FOOTER
# ==========================================

tk.Label(
    window,
    text="SMART MOBILITY TECHNOLOGY",
    font=("Arial", 9, "bold"),
    fg="#607D91",
    bg=BG
).pack(pady=15)

# ==========================================
# RUN APPLICATION
# ==========================================

window.mainloop()