"""
Heat transfer through a multilayer wall
Steady-state 1D conduction with convection on both sides.

Run:
    python main.py
Optional:
    python main.py --no-plot
"""

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# --------------------------- Physical situation ---------------------------
# A building wall consists of three layers:
# inside air -> plaster -> brick -> insulation -> outside air.
# Values are illustrative; replace them with measured or course-given data.

AREA = 10.0                 # wall area [m^2]
T_IN = 20.0                 # indoor air temperature [degC]
T_OUT = 0.0                 # outdoor air temperature [degC]
H_IN = 8.0                  # indoor convection coefficient [W/(m^2 K)]
H_OUT = 25.0                 # outdoor convection coefficient [W/(m^2 K)]

LAYERS = [
    {"name": "Plaster",     "thickness": 0.020, "conductivity": 0.70},
    {"name": "Brick",       "thickness": 0.200, "conductivity": 0.72},
    {"name": "Insulation",  "thickness": 0.080, "conductivity": 0.040},
]
# --------------------------------------------------------------------------


def calculate_resistances():
    """Return convection, layer, and total thermal resistances [K/W]."""
    r_inside = 1.0 / (H_IN * AREA)
    layer_resistances = [
        layer["thickness"] / (layer["conductivity"] * AREA)
        for layer in LAYERS
    ]
    r_outside = 1.0 / (H_OUT * AREA)
    r_total = r_inside + sum(layer_resistances) + r_outside
    return r_inside, layer_resistances, r_outside, r_total


def calculate_heat_transfer():
    """Calculate heat rate, heat flux, and interface temperatures."""
    r_in, r_layers, r_out, r_total = calculate_resistances()
    delta_t = T_IN - T_OUT
    heat_rate = delta_t / r_total             # [W], positive inside -> outside
    heat_flux = heat_rate / AREA              # [W/m^2]

    # Temperature drops across each resistance, starting from indoor air.
    temperatures = [T_IN]
    current_temp = T_IN
    for resistance in [r_in] + r_layers + [r_out]:
        current_temp -= heat_rate * resistance
        temperatures.append(current_temp)

    return {
        "r_inside": r_in,
        "r_layers": r_layers,
        "r_outside": r_out,
        "r_total": r_total,
        "heat_rate": heat_rate,
        "heat_flux": heat_flux,
        "temperatures": temperatures,
    }


def build_temperature_profile(result, points_per_layer=30):
    """Build x-T coordinates for a piecewise-linear wall temperature profile."""
    x_values = [0.0]
    t_values = [result["temperatures"][1]]  # wall inner surface

    x_position = 0.0
    current_temperature = result["temperatures"][1]

    for index, layer in enumerate(LAYERS):
        x_next = x_position + layer["thickness"]
        next_temperature = result["temperatures"][index + 2]
        xs = np.linspace(x_position, x_next, points_per_layer + 1)[1:]
        ts = np.linspace(current_temperature, next_temperature,
                         points_per_layer + 1)[1:]
        x_values.extend(xs.tolist())
        t_values.extend(ts.tolist())
        x_position = x_next
        current_temperature = next_temperature

    return np.array(x_values), np.array(t_values)


def save_results(result, output_dir):
    """Save numerical results in CSV format."""
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "results.csv"

    rows = [
        ("Indoor air temperature", T_IN, "degC"),
        ("Outdoor air temperature", T_OUT, "degC"),
        ("Wall area", AREA, "m^2"),
        ("Total thermal resistance", result["r_total"], "K/W"),
        ("Heat transfer rate", result["heat_rate"], "W"),
        ("Heat flux", result["heat_flux"], "W/m^2"),
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Quantity", "Value", "Unit"])
        writer.writerows(rows)

    return csv_path


def print_report(result):
    """Print a clear report in the terminal."""
    print("\\n" + "=" * 58)
    print(" HEAT TRANSFER THROUGH A MULTILAYER WALL — RESULTS")
    print("=" * 58)
    print(f"Wall area:                    {AREA:.2f} m²")
    print(f"Indoor air temperature:       {T_IN:.2f} °C")
    print(f"Outdoor air temperature:      {T_OUT:.2f} °C")
    print(f"Total thermal resistance:     {result['r_total']:.5f} K/W")
    print(f"Heat transfer rate:           {result['heat_rate']:.2f} W")
    print(f"Heat flux:                    {result['heat_flux']:.2f} W/m²")
    print("\\nTemperatures from indoor air to outdoor air:")
    labels = ["Indoor air", "Inner wall surface"] + [
        f"After {layer['name']}" for layer in LAYERS
    ] + ["Outdoor air"]
    for label, temperature in zip(labels, result["temperatures"]):
        print(f"  {label:<25} {temperature:8.3f} °C")
    print("=" * 58 + "\\n")


def create_plot(result, output_dir):
    """Plot the temperature profile across the wall."""
    x, temperature = build_temperature_profile(result)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(x, temperature, linewidth=2.5, marker="o", markersize=3)
    ax.set_title("Steady-state temperature profile through the wall")
    ax.set_xlabel("Position through wall, x [m]")
    ax.set_ylabel("Temperature [°C]")
    ax.grid(True, linestyle="--", alpha=0.5)

    boundaries = [0.0]
    total = 0.0
    for layer in LAYERS:
        total += layer["thickness"]
        boundaries.append(total)
    for boundary in boundaries:
        ax.axvline(boundary, linestyle=":", alpha=0.6)

    layer_centers = []
    left = 0.0
    for layer in LAYERS:
        center = left + layer["thickness"] / 2
        layer_centers.append(center)
        left += layer["thickness"]
    for center, layer in zip(layer_centers, LAYERS):
        ax.text(center, ax.get_ylim()[0], layer["name"],
                ha="center", va="bottom", fontsize=8)

    fig.tight_layout()
    output_dir.mkdir(parents=True, exist_ok=True)
    image_path = output_dir / "temperature_profile.png"
    fig.savefig(image_path, dpi=200)
    plt.show()
    return image_path


def main():
    parser = argparse.ArgumentParser(
        description="Model steady 1D heat transfer through a multilayer wall."
    )
    parser.add_argument("--no-plot", action="store_true",
                        help="Calculate and save results without displaying a plot.")
    args = parser.parse_args()

    result = calculate_heat_transfer()
    print_report(result)

    output_dir = Path(__file__).parent / "results"
    csv_path = save_results(result, output_dir)
    print(f"CSV results saved to: {csv_path}")

    if not args.no_plot:
        image_path = create_plot(result, output_dir)
        print(f"Temperature plot saved to: {image_path}")


if __name__ == "__main__":
    main()
