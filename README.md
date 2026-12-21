# Heat Transfer Through a Multilayer Wall

A Python project for studying **steady-state heat transfer** through a composite building wall. It is suitable as an introductory university physics / heat-transfer project.

## 1. Physical situation

Consider a wall separating a warm indoor room from a colder outdoor environment. The wall is made of three layers:

1. Plaster
2. Brick
3. Thermal insulation

Heat travels from the indoor air to the outdoor air. The model includes:
- convection between indoor air and the inner wall surface;
- one-dimensional conduction through each solid layer;
- convection between the outer wall surface and outdoor air.

The project calculates the total thermal resistance, heat-transfer rate, heat flux, and temperatures at the interfaces. It also plots the temperature profile through the wall.

> The numerical values in the script are illustrative assumptions for an educational model. Replace them with values supplied by your instructor or measured experimentally.

## 2. Governing equations

For convection:

\[
R_{conv} = \frac{1}{hA}
\]

For conduction through a plane layer:

\[
R_{cond} = \frac{e}{\lambda A}
\]

For layers in series:

\[
R_{tot} = \frac{1}{h_iA} +
\sum_j \frac{e_j}{\lambda_j A} +
\frac{1}{h_eA}
\]

The steady heat-transfer rate is:

\[
\dot Q = \frac{T_i-T_e}{R_{tot}}
\]

The heat flux is:

\[
q'' = \frac{\dot Q}{A}
\]

where:
- \(A\): wall area (m²)
- \(h_i, h_e\): convection coefficients (W m⁻² K⁻¹)
- \(e_j\): layer thickness (m)
- \(\lambda_j\): thermal conductivity (W m⁻¹ K⁻¹)
- \(T_i, T_e\): indoor and outdoor air temperatures (°C or K for a temperature difference)
- \(R\): thermal resistance (K W⁻¹)

## 3. Example input data

| Parameter | Value |
|---|---:|
| Wall area | 10 m² |
| Indoor air temperature | 20 °C |
| Outdoor air temperature | 0 °C |
| Indoor convection coefficient | 8 W/(m²·K) |
| Outdoor convection coefficient | 25 W/(m²·K) |
| Plaster thickness | 0.020 m |
| Plaster conductivity | 0.70 W/(m·K) |
| Brick thickness | 0.200 m |
| Brick conductivity | 0.72 W/(m·K) |
| Insulation thickness | 0.080 m |
| Insulation conductivity | 0.040 W/(m·K) |

## 4. Project structure

```text
heat-transfer-multilayer-wall/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── results/                 # generated when the program runs
    ├── results.csv
    └── temperature_profile.png
```

## 5. Installation

Python 3.9 or newer is recommended.

Clone the repository:

```bash
git clone https://github.com/zinouadoul/heat-transfer-multilayer-wall.git
cd heat-transfer-multilayer-wall
```

Create and activate a virtual environment (optional but recommended):

**Windows**
```bash
python -m venv .venv
.venv\\Scripts\\activate
```

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 6. Run the simulation

```bash
python main.py
```

To calculate and save the CSV without displaying the graph:

```bash
python main.py --no-plot
```

You can also open `main.py` in Spyder and click **Run**.

## 7. Outputs

The program:
- displays the total thermal resistance;
- calculates the heat-transfer rate in watts;
- calculates the heat flux in W/m²;
- prints the temperature at each interface;
- saves numerical results in `results/results.csv`;
- saves a graph in `results/temperature_profile.png`.

## 8. Model assumptions and limitations

This is a simplified one-dimensional steady-state model. It assumes:
- constant thermal conductivity in each layer;
- constant convection coefficients;
- no heat generation inside the wall;
- perfect contact between layers (no contact resistance);
- no thermal bridges or lateral heat flow;
- temperatures and properties do not vary with time.

The model does not simulate transient heating or cooling.

## 9. Ideas for further development

- Compare walls with and without insulation.
- Change the thickness or conductivity of each material.
- Study the effect of indoor and outdoor temperatures.
- Add contact thermal resistance between layers.
- Extend the model to transient heat conduction.
- Compare the analytical results with experimental measurements.

## 10. Suggested project description for GitHub

**Short description:**

> Python simulation of steady-state heat transfer through a multilayer wall using thermal-resistance networks. Calculates heat loss, heat flux, interface temperatures, and plots the temperature profile.

**Topics:** `physics`, `heat-transfer`, `thermodynamics`, `conduction`, `convection`, `python`, `USTHB`

## 11. Author

**Name:** Zineddine Adoul  
**University:** USTHB – Faculty of Physics  
**Field:** Physics  
**Course:** Heat Transfer  
**Academic year:** 2026–2027

## 12. References

- Course notes and tutorials on heat transfer.
- Incropera et al., *Fundamentals of Heat and Mass Transfer*.
- Çengel and Ghajar, *Heat and Mass Transfer: Fundamentals and Applications*.
