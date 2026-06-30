# uav-mine-blast-analysis

# UAV-Based Mine Blast Analysis and Fragmentation Prediction

A mining engineering project integrating UAV photogrammetry, terrain analysis, blast design calculations, fragmentation prediction, and safety evaluation into a single interactive engineering workflow.

This project was developed to connect **geospatial mine survey data** directly with **blast engineering decisions**, moving beyond conventional terrain-only analysis.

---

## Project Objective

The main objective of this project is to build a workflow where real UAV-derived mine terrain data can be used to:

- Analyze bench geometry
- Design blast parameters
- Estimate rock volume broken per blast
- Predict fragmentation outcomes using Kuz-Ram model
- Evaluate operational safety constraints
- Compare multiple mine benches in one analysis system

Instead of treating mine surveying and blasting as separate tasks, this project connects them in a single pipeline.

---

## Complete Workflow

The project follows the following engineering workflow:

```text
UAV Survey
 ↓
WebODM / RealitySCAN Photogrammetry Processing
 ↓
Orthophoto + DSM + Terrain Model
 ↓
QGIS Terrain Analysis / RealitySCAN
 ↓
Bench Geometry Extraction
 ↓
Blast Design Calculation
 ↓
Fragmentation Prediction (Kuz-Ram Model)
 ↓
Safety Evaluation
 ↓
Visualization and Report Generation
```

---

## Data Processing Stage

### UAV Photogrammetry

Raw UAV imagery was processed using:

- WebODM

Generated outputs:

- Orthophoto
- Digital Surface Model (DSM)
- Terrain model

---

### Terrain Analysis

Terrain analysis was performed using:

- QGIS

Extracted parameters:

- Bench height
- Slope angle
- Terrain classification
- Mine geometry

Outputs generated:

- Slope map
- Contour map
- Terrain visualization

---

## Engineering Models Implemented

### 1. Blast Design Model

Blast design calculations estimate:

- Burden
- Spacing
- Rock volume broken per blast hole

Basic equations used:

```text
Burden = Burden Multiplier × Hole Diameter

Spacing = Burden × Spacing Factor

Volume = Height × Burden × Spacing
```

---

### 2. Fragmentation Prediction Model

Fragmentation behavior is estimated using the **Kuz-Ram fragmentation model**.

Parameters calculated:

- Charge mass
- Powder factor
- X50 fragmentation size

Purpose:

- Predict average rock fragment size after blasting
- Compare fragmentation efficiency between benches

---

### 3. Safety Evaluation Module

A safety validation layer checks whether bench geometry falls within acceptable operational limits.

Parameters evaluated:

- Bench height
- Slope angle

Safety classes:

- Safe
- Moderate Risk
- Unsafe

This helps evaluate whether blast planning remains within operational safety constraints.

---

## Application Features

The project includes an interactive web application built using Streamlit.

Features:

- Multi-bench analysis
- Dynamic input for any number of mine benches
- Blast design calculation
- Fragmentation prediction
- Powder factor calculation
- Safety classification
- Comparative visualization graphs
- CSV export for reporting
- UAV terrain image visualization

---

## Technology Stack

Software and tools used:

- Python
- Streamlit
- Pandas
- Matplotlib
- Pillow
- WebODM
- QGIS

---

## Project Structure

```text
uav_blast_project/

app.py
blast_functions.py
fragmentation_functions.py
safety_functions.py
constants.py
requirements.txt
README.md

images/
 mine_view.png
```

---

## Example Output Parameters

For each bench the system calculates:

- Bench Height
- Slope Angle
- Burden
- Spacing
- Rock Volume
- Charge Mass
- Powder Factor
- X50 Fragmentation Size
- Safety Classification

Results are shown as:

- Comparative table
- Graph visualization
- CSV downloadable report

---

## Engineering Significance

Traditional mine survey workflows often stop at terrain analysis.

This project extends the workflow further by connecting terrain data directly with blast engineering and fragmentation prediction.

The objective is to demonstrate how UAV-based mine surveying can support downstream operational decision making rather than remaining limited to mapping alone.

---

## Future Improvements

Possible future extensions:

- AI-based blast parameter optimization
- Machine learning fragmentation prediction
- Vibration prediction models
- Flyrock prediction module
- Bench recommendation engine
- Integration with real-time drone survey pipelines

---

## Author

Durbadal Rajak

B.Tech Mining Engineering

Focused on mining engineering, geospatial analysis, mine planning, and computational modeling.
