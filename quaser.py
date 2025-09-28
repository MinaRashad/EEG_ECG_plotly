import pandas as pd
import numpy as np
import plotly.graph_objs as go
from plotly.subplots import make_subplots


df = pd.read_csv('./EEG and ECG data_02_raw.csv', skiprows=14)

channels_info = {
    # EEG is in 1000 microvolts
    "EEG": [
            "Fz", "Cz", "P3", "C3", "F3", "F4", "C4", "P4",
            "Fp1", "Fp2", "T3", "T4", "T5", "T6",
            "O1", "O2", "F7", "F8",
            "A1", "A2", "Pz"
        ],
    # tens to hundreds of microvolts
    "ECG":  [
            "X1:LEOG",
            "X2:REOG"
        ],
    "CM": [
            "CM"
    ]
}


# plot EEG, ECG,CM seperately
df_EEG = df[channels_info["EEG"]]
df_ECG = df[channels_info["ECG"]]
df_CM = df["CM"]

fig = make_subplots(
    rows=3, cols=1, 
    shared_xaxes=True,
    vertical_spacing=0.1,
    subplot_titles=["EEG Channels", "ECG Channels", "CM Channel"]
)

# EEG subplot: stacked lines
for ch in df_EEG.columns:
    fig.add_trace(go.Scatter(x=df_EEG.index, y=df_EEG[ch], name=ch, line=dict(width=1)),
                  row=1, col=1)

# Add CM channel
fig.add_trace(go.Scatter(x=df_CM.index, y=df_CM, name="CM", line=dict(width=2, color='black')),
              row=3, col=1)

# ECG subplot
for ch in df_ECG.columns:
    fig.add_trace(go.Scatter(x=df_ECG.index, y=df_ECG[ch], name=ch, line=dict(width=2)),
                  row=2, col=1)

fig.update_xaxes(
    fixedrange=False,
)
# Add range slider + layout tweaks
fig.update_layout(
    height=1000,  # adjust based on number of channels
    title="EEG and ECG/CM Time-Series",
    dragmode="pan",
    yaxis_title="µV",
)

window_size = 50   # number of samples to show per frame
step_size = 50      # how much to slide each frame
n_samples = len(df)

# add button to toggle legend
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="left",
            buttons=[
                dict(
                    label="Show Legend",
                    method="relayout",
                    args=[{"showlegend": True}],
                ),
                dict(
                    label="Hide Legend",
                    method="relayout",
                    args=[{"showlegend": False}],
                ),
            ],
            pad={"r": 10, "t": 10},
            showactive=True,
            x=1.1,
            xanchor="right",
            y=1.1,
            yanchor="top"
        ),
        # normalize All channels
        dict(
            type="buttons",
            direction="left",
            buttons=[
                dict(
                    label="Normalize",
                    method="update",
                    args=[{"y": [df_EEG[ch]/np.max(np.abs(df_EEG[ch])) for ch in df_EEG.columns] + 
                                  [df_ECG[ch]/np.max(np.abs(df_ECG[ch])) for ch in df_ECG.columns] + 
                                  [df_CM/np.max(np.abs(df_CM))]}],
                ),
                dict(
                    label="Original",
                    method="update",
                    args=[{"y": [df_EEG[ch] for ch in df_EEG.columns] + 
                                  [df_ECG[ch] for ch in df_ECG.columns] + 
                                  [df_CM]}],
                ),
            ],
            pad={"r": 10, "t": 10},
            showactive=True,
            x=0.8,
            xanchor="right",
            y=1.1,
            yanchor="top"
        )
    ]
)




fig.write_html("plot.html")