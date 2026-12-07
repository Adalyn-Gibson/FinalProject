import streamlit as st
import altair as alt
from vega_datasets import data
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import astropy.constants as c
import astropy.units as u
from ExocometPopulation import theory_rbreak
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import linregress
import re

st.set_page_config(page_title="Exocomet Exploration", layout="wide")
st.image("/Users/adalyngibson/Documents/Github/MidtermProject/figures/comet_picture.jpg", caption="Comet Illustration from Star Walk")
st.write("What is an exocomet? An exocomet is like any comet in our solar system, think of the icy spherical bodies with large tails as pictured above, but the exo means it exists in another stellar systems, orbiting a star other than our Sun. Scientists care about gaining an understanding of exocomets because of their applications to planet formation science and to interstellar object science. Interstellar objects are exocomets that have escaped their system and have ended up in ours!")
st.write("This Application allows you to understand the difference between solar system comet populations and exocomet populations.")


# adapting from matplotlib to altair
# bp = beta pic
# rz = rz psc

st.title("Cumulative Size Distribution of Exocomet and Comet Radii")
st.write("Explore what the size distribution of exocomets in the local galaxy look like. This visualization shows how many exocomets exist in a system above a certain radius (units of kilometers (km) - 1 km is the size of a soccer field). RZ Psc has two populations of exocomets represented by the broken size distribution in blue. The dotted lines represent the different solar system comet populations and the solid lines represent the different exocomet systems. Click on the line to view specifics of the system.")


# add deselect feature - seen in other people's projects: 
DATA_PATH00 = Path(__file__).parent / "data" / "midtermdata.csv"
df = pd.read_csv(DATA_PATH00)
exclude_stars = ["Beta Pictoris", "RZ Psc"]
available_stars = [s for s in sorted(df["star"].dropna().unique()) if s not in exclude_stars]

selected_stars = st.multiselect(
    "Choose solar populations to display",
    options=available_stars,
    default=available_stars
)
filtered_df = df[df["star"].isin(selected_stars)].copy()

df_bp = df[df["TIC_ID"] == 270577175].copy()
row_bp = df_bp.iloc[0]

df_rz = df[df["TIC_ID"] == 15693497].copy()
row_rz_0 = df_rz.iloc[0]
row_rz_1 = df_rz.iloc[1]
# size dist data
DATA_PATH01 = Path(__file__).parent / "data" / "model_results_rzpsc.csv"
DATA_PATH02 = Path(__file__).parent / "data" / "radii_bp.csv"
df_RZ = pd.read_csv(DATA_PATH01)
df_BP = pd.read_csv(DATA_PATH02)

df_solor = filtered_df[(filtered_df["TIC_ID"] != 270577175) & (filtered_df["TIC_ID"] != 15693497)].copy()

bp_df = pd.DataFrame([{
    "star": row_bp["star"],
    "spec_type": row_bp["spec_type"],
    "telescope": row_bp["telescope"],
    "x1": row_bp["x1"],
    "x2": row_bp["x2"],
    "y1": row_bp["y1"],
    "y2": row_bp["y2"]
}])


rz_df = pd.DataFrame([
    {
        "star": row_rz_0["star"],
        "spec_type": row_rz_0["spec_type"],
        "telescope": row_rz_0["telescope"],
        "x1": row_rz_0["x1"],
        "x2": row_rz_0["x2"],
        "y1": row_rz_0["y1"],
        "y2": row_rz_0["y2"]
    },
    {
        "star": row_rz_1["star"],
        "spec_type": row_rz_1["spec_type"],
        "telescope": row_rz_1["telescope"],
        "x1": row_rz_1["x1"],
        "x2": row_rz_1["x2"],
        "y1": row_rz_1["y1"],
        "y2": row_rz_1["y2"]
    }
])


solar_df = df_solor[["star", "spec_type", "telescope", "x1", "x2", "y1", "y2"]].copy()


bp_chart = (
    alt.Chart(bp_df)
    .mark_rule(color="orange", strokeWidth=2) 
    .encode(
        x=alt.X("x1:Q", scale=alt.Scale(type="log"), title="Radius of (Exo)Comet (km)", axis=alt.Axis(titleFontSize=22)), 
        x2="x2:Q",
        y=alt.Y("y1:Q", scale=alt.Scale(type="log"), title="Cumulative Number of Excomets / day (>R)", axis=alt.Axis(titleFontSize=22)),
        y2="y2:Q",
        tooltip=["star:N", "spec_type:N", "telescope:N"]
    )
)

rz_chart = (
    alt.Chart(rz_df)
    .mark_rule(color="black", strokeWidth=2) 
    .encode(
        x=alt.X("x1:Q", scale=alt.Scale(type="log")),
        x2="x2:Q",
        y=alt.Y("y1:Q", scale=alt.Scale(type="log")),
        y2="y2:Q",
        color=alt.Color("star:N", legend=None),
        tooltip=["star:N", "spec_type:N", "telescope:N"]
    )
)


solar_chart = (
    alt.Chart(solar_df)
    .mark_rule(color="lightgray", opacity=0.7, strokeDash=[6, 3])
    .encode(
        x=alt.X("x1:Q", scale=alt.Scale(type="log")),
        x2="x2:Q",
        y=alt.Y("y1:Q", scale=alt.Scale(type="log")),
        y2="y2:Q",
        tooltip=["star:N", "spec_type:N", "telescope:N"]
    )
)

rz_scatter = (
    alt.Chart(df_RZ)
    .mark_circle(size=80, color="#CF3D37", opacity=0.8)
    .encode(
        x=alt.X("radii:Q", scale=alt.Scale(type="log")),
        y=alt.Y("counts_day:Q", scale=alt.Scale(type="log")),
        tooltip=[
            alt.Tooltip("radii:Q", title="Radius (km)"),
            alt.Tooltip("counts_day:Q", title="Exocomets/day (at this radius or smaller)")
        ]
    )
)

bp_scatter = (
    alt.Chart(df_BP)
    .mark_circle(size=80, color="#413CD2", opacity=0.8)
    .encode(
        x=alt.X("radii:Q", scale=alt.Scale(type="log")),
        y=alt.Y("counts_day:Q", scale=alt.Scale(type="log")),
        tooltip=[
            alt.Tooltip("radii:Q", title="Radius (km)"),
            alt.Tooltip("counts_day:Q", title="Exocomets/day (at this radius or smaller)")
        ]
    )
)

chart_scat = (
    solar_chart
    + rz_chart
    + bp_chart
    + rz_scatter
    + bp_scatter
).properties(
    width=800,
    height=800,
    title=alt.TitleParams(
        text="Beta Pictoris vs. RZ Psc vs. Solar System Populations",
        fontSize=22)
).interactive()
st.altair_chart(chart_scat)




# adopted from exocomet-population-build.ipynb:
st.title("The RZ Psc Exocomet System Throughout Time")
st.write("Explore the predicted exocomet size distribution throughout system evolution.")

DATA_PATH = Path(__file__).parent / "data" / "absorption_depths.csv"

df_ab = pd.read_csv(DATA_PATH)
AD = df_ab["absorption_depth"].to_numpy()
AD_breaks = {"Late Disk Dispersal":10e6, "Early Terrestrial Planet Assembly": 20e6, "RZ Psc Current Age":35e6, "Mid Terrestrial Planet Assembly": 50e6, "Late Terrestrial Planet Assembly":100e6, "Dynamical Stabilization": 1e9, "Solar System Age":5e9}

selected_age = st.selectbox(
    "Select Population Age",
    options=list(AD_breaks.keys())
)

age = AD_breaks[selected_age]

r_break_min, r_break_mid, r_break_max, f_min, f_mid, f_max = theory_rbreak(age)

radii_max = np.sort(f_max * AD)

cumulative_counts_max_scale = (
    np.arange(len(radii_max), 0, -1) / 60.5
)

plot_df = pd.DataFrame({
    "Radius (km)": radii_max,
    "Cumulative Number of Excomets / day (>R)": cumulative_counts_max_scale
})

chart = (
    alt.Chart(plot_df)
    .mark_circle(
        size=100, color="#0800FF", opacity=0.8
    )
    .encode(
        x=alt.X(
            "Radius (km):Q",
            scale=alt.Scale(type="log", domain=[0.2, 70], clamp=True),
            title="Radius (km)", axis=alt.Axis(titleFontSize=22)
        ),
        y=alt.Y(
            "Cumulative Number of Excomets / day (>R):Q",
            scale=alt.Scale(type="log"),
            title="Cumulative Number of Excomets / day (>R)", axis=alt.Axis(titleFontSize=22)
        ),
        tooltip=[
            alt.Tooltip("Radius (km):Q"),
            alt.Tooltip(
                "Cumulative Number of Excomets / day (>R):Q")
        ]
    )
    .properties(
        width=800,
        height=800,
        title=f"Age: {age:.2e} years, Beta = 3.0, R_break = {r_break_max:.2f} km"
    )
).interactive()

st.altair_chart(chart)
st.write("This plot is based off of Absorption depths from one star (RZ Psc) and we are extrapolating for if RZ Psc was a different age, the assumption here is that the number of coments in each size group isn't necessarily shifting which may be incorrect. Nonetheless this is still a powerful tool for understanding how an exocomet size distribution evolves in time.")


# new data from JPL

df_select = pd.read_csv(Path(__file__).parent / "data" / "comet_data.csv")

classes = {"Jupiter Family Comets":["JFc", "JFC"], "Encke-type Comets": ["ETc"], "Halley-type Comets":["HTC"], "Comets": ["COM"],}
options = {"All": [code for codes in classes.values() for code in codes],**classes,}
# added select box feature
selected_class = st.selectbox("Select comet population:",list(options.keys()),)
pattern = "|".join(re.escape(x) for x in options[selected_class])

df_sizes = df_select[df_select["class"].str.contains(pattern, case=False, na=False, regex=True)].copy()
df_sizes["diameter"] = pd.to_numeric(df_sizes["diameter"])
df_sizes = df_sizes[df_sizes["diameter"].notna() & (df_sizes["diameter"] > 0)].copy()

# radius
df_sizes["radii"] = df_sizes["diameter"] / 2
# sorted 
df_sizes = df_sizes.sort_values("radii")
# counts
df_sizes["cumulative_count"] = (len(df_sizes) - np.arange(len(df_sizes)))
# plot removal
size_distribution = (df_sizes.groupby("radii", as_index=False)["cumulative_count"].max())

# want seperate fits below and above median radius
median_radius = df_sizes["radii"].median()
# small - below median 
small = size_distribution[size_distribution["radii"] <= median_radius].copy()
# large - above median 
large = size_distribution[size_distribution["radii"] > median_radius].copy()


def fit_powerlaw(data):

    if len(data) < 2:
        return None

    x = np.log10(data["radii"])
    y = np.log10(data["cumulative_count"])

    fit = linregress(x, y)

    alpha = -fit.slope
    A = 10**fit.intercept

    return alpha, A, fit.rvalue**2


small_fit = fit_powerlaw(small)
large_fit = fit_powerlaw(large)

fit_data = []
smoothness = 100
# do for loop for safety
if small_fit is not None:

    alpha_small, A_small, r2_small = small_fit

    radii_small = np.logspace(np.log10(small["radii"].min()),np.log10(small["radii"].max()),smoothness)

    counts_small = A_small * radii_small**(-alpha_small)

    for r, c in zip(radii_small, counts_small):
        fit_data.append({
            "radii": r,
            "count": c,
            "population": "Small comets"
        })


if large_fit is not None:

    alpha_large, A_large, r2_large = large_fit

    radii_large = np.logspace(np.log10(large["radii"].min()),np.log10(large["radii"].max()),smoothness)

    counts_large = A_large * radii_large**(-alpha_large)

    for r, c in zip(radii_large, counts_large):
        fit_data.append({
            "radii": r,
            "count": c,
            "population": "Large comets" # change label
        })


df_fits = pd.DataFrame(fit_data)

scatter = alt.Chart(size_distribution).mark_circle(
    size=45,
    color="#EC663E",
    opacity=0.8
).encode(
    x=alt.X(
        "radii:Q",
        scale=alt.Scale(type="log"),
        title="Radius of Comet (km)", axis=alt.Axis(titleFontSize=22)
    ),
    y=alt.Y(
        "cumulative_count:Q",
        scale=alt.Scale(type="log"),
        title="Cumulative Number of Comets (>R)", axis=alt.Axis(titleFontSize=22)
    ),
    tooltip=[
        alt.Tooltip("radii:Q", title="Radius (km)", format=".3f"),
        alt.Tooltip("cumulative_count:Q", title="Cumulative Count")
    ]
)

# putting into legend instead of annotations
legend_labels = {}

if small_fit is not None:
    legend_labels["Small comets"] = (
        f"Comets < Median Radius \t(slope={-alpha_small:.2f}, R^2={r2_small:.3f})"
    )
if large_fit is not None:
    legend_labels["Large comets"] = (
        f"Comets > Median Radius \t(slope={-alpha_large:.2f}, R^2={r2_large:.3f})"
    )
df_fits["population_label"] = df_fits["population"].map(legend_labels)

# power-law fit lines
if len(df_fits) > 0:

    fits = alt.Chart(df_fits).mark_line(
        strokeWidth=2.5
    ).encode(
        x=alt.X("radii:Q", scale=alt.Scale(type="log")),
        y=alt.Y("count:Q", scale=alt.Scale(type="log")),
        color=alt.Color(
            "population:N",
            scale=alt.Scale(
                domain=[legend_labels["Small comets"], legend_labels["Large comets"]],
                range=["#F0C808", "#7DA7C6"]
            ),
            legend=alt.Legend(title="Power-law fits", labelLimit=0, symbolStrokeWidth=3)
        ),
        tooltip=[
            "population:N",
            alt.Tooltip("radii:Q", format=".3f"),
            alt.Tooltip("count:Q", format=".2f")
        ]
    )

else:
    fits = alt.Chart(pd.DataFrame({
        "radii": [], "count": [], "population": []
    })).mark_line()


# median radius line
median_df = pd.DataFrame({
    "median_radius": [median_radius]
})

median_line = alt.Chart(median_df).mark_rule(
    color="#A4A4A4",
    strokeDash=[6, 4],
    strokeWidth=2
).encode(
    x=alt.X("median_radius:Q"),
    tooltip=[
        alt.Tooltip(
            "median_radius:Q",
            title="Median radius (km)",
            format=".3f"
        )
    ]
)




# Combine plots
chart = (
    scatter +
    fits +
    median_line
).properties(
    width=800,
    height=800,
    title=f"{selected_class} Size Distribution"
).configure_axis(
    grid=True,
    gridOpacity=0.2
).configure_title(
    fontSize=20,
    anchor="middle"
).interactive()

st.altair_chart(
    chart,
    use_container_width=True
)

# boxplot:

st.title("Distribution of Exocomet and Comet Radii")
st.write("Explore the Minimum and Maximum Radii for the Distributions with this boxplot. This application allows you to explore exocomets in our local galaxy by viewing the distributions of the minimum and maximum radii for all populations. Click on the boxes to view details of the minimum and maximum radii.")


df_alt = df.melt(value_vars=["x1", "x2"], var_name="type_raw", value_name="radius")
df_alt["type"] = df_alt["type_raw"].map({"x1": "Min Radius", "x2": "Max Radius"})

box = (
    alt.Chart(df_alt)
    .mark_boxplot(extent="min-max", size=60)
    .encode(
        x=alt.X("type:N", title="Minimum and Maximum Radii Across All Populations", sort=["Min Radius", "Max Radius"], axis=alt.Axis(labelFontSize=22, titleFontSize=22, labelAngle=0)),
        y=alt.Y("radius:Q", title="Radius of (Exo)Comet (km)", axis=alt.Axis(labelFontSize=22, titleFontSize=22)),
        color=alt.Color("type:N", scale=alt.Scale(
                domain=["Min Radius", "Max Radius"],
                range=["#70D6FF", "#FF9770"] 
            ),legend=None), stroke=alt.value("white")))

chart_box = (alt.layer(box).properties(width=800, height=450, title="Radius Distribution for all Populations").configure_title(fontSize=22).configure_axis(labelFontSize=22, titleFontSize=22))

st.altair_chart(chart_box, use_container_width=True)

st.write("This project shows that exocomet and solar system comet populations are similar.")
