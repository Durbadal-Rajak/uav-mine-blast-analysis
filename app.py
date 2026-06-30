import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

import blast_functions
import fragmentation_functions 
import safety_functions 


st.title("UAV Based Mine Blast Analysis")

st.write("Enter mine bench data below")

image = Image.open("Screenshot 2026-06-30 114634.png")

st.image(
    image,
    caption="UAV Terrain Model Used For Analysis",
    use_container_width=True
)


# how many benches
num_benches = st.number_input(
    "Number of benches",
    min_value=1,
    step=1
)


bench_data = []


# taking inputs
for i in range(num_benches):

    st.subheader(f"Bench {i+1}")

    bench_name = st.text_input(
        f"Bench Name {i+1}",
        key=f"name_{i}"
    )

    height = st.number_input(
        f"Bench Height {i+1} (m)",
        min_value=1.0,
        key=f"height_{i}"
    )

    slope = st.number_input(
        f"Slope Angle {i+1} (degree)",
        min_value=0.0,
        key=f"slope_{i}"
    )

    bench_data.append({
        "name": bench_name,
        "height": height,
        "slope": slope
    })


# calculation button
if st.button("Calculate"):

    results = []

    for bench in bench_data:

        name = bench["name"]
        height = bench["height"]
        slope = bench["slope"]

        # blast calculations
        burden, spacing = blast_functions.blast_design()
        volume = blast_functions.rock_volume(height, burden, spacing)

        # fragmentation calculations
        charge = fragmentation_functions.charge_mass(height)
        pf = fragmentation_functions.powder_factor(charge, volume)
        x50 = fragmentation_functions.fragmentation_size(volume, charge)

        # safety check
        status = safety_functions.final_status(height, slope)

        # save result
        row = {
            "Bench": name,
            "Height (m)": height,
            "Slope (°)": slope,
            "Burden (m)": round(burden, 2),
            "Spacing (m)": round(spacing, 2),
            "Volume (m3)": round(volume, 2),
            "Charge (kg)": round(charge, 2),
            "Powder Factor": round(pf, 3),
            "X50 (cm)": round(x50, 2),
            "Safety": status
        }

        results.append(row)

    # dataframe
    df = pd.DataFrame(results)

    st.subheader("Final Results")

    st.dataframe(df)
    # -----------------------------
 # Graph 1
    st.subheader("Fragmentation Comparison (X50)")

    fig1, ax1 = plt.subplots()

    ax1.bar(df["Bench"], df["X50 (cm)"])

    ax1.set_xlabel("Bench")
    ax1.set_ylabel("X50 (cm)")

    st.pyplot(fig1)


    # Graph 2
    st.subheader("Powder Factor Comparison")

    fig2, ax2 = plt.subplots()

    ax2.bar(df["Bench"], df["Powder Factor"])

    ax2.set_xlabel("Bench")
    ax2.set_ylabel("Powder Factor")

    st.pyplot(fig2)


    # CSV Export
    csv_file = df.to_csv(index=False)

    st.download_button(
        label="Download Results CSV",
        data=csv_file,
        file_name="mine_blast_results.csv",
        mime="text/csv"
    )


