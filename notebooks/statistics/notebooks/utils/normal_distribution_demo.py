import numpy as np
import plotly.graph_objects as go
from ipywidgets import interact


def normal_distribution():

    @interact(
        mean=(-10.0, 10.0, 0.5),
        std=(0.5, 8.0, 0.5)
    )
    def _plot(mean=0, std=1):

        x = np.linspace(-20, 20, 1000)

        y = (
            1 / (std * np.sqrt(2 * np.pi))
        ) * np.exp(
            -0.5 * ((x - mean) / std) ** 2
        )

        fig = go.Figure()

        mask = (
            (x >= mean - std) &
            (x <= mean + std)
        )

        fig.add_trace(
            go.Scatter(
                x=x[mask],
                y=y[mask],
                fill="tozeroy",
                mode="lines",
                line=dict(color="rgba(0,100,255,0)"),
                fillcolor="rgba(0,100,255,0.3)",
                name="Within ±1 SD"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=x,
                y=y,
                mode="lines",
                line=dict(width=3),
                name="Distribution"
            )
        )

        fig.add_vline(
            x=mean,
            line_width=3,
            annotation_text="Mean"
        )

        fig.add_vline(
            x=mean - std,
            line_dash="dash",
            annotation_text="-1 SD"
        )

        fig.add_vline(
            x=mean + std,
            line_dash="dash",
            annotation_text="+1 SD"
        )

        fig.update_layout(
            title=f"Mean = {mean:.1f}, SD = {std:.1f}",
            xaxis_title="Value",
            yaxis_title="Density",
            xaxis_range=[-20, 20],
            yaxis_range=[0, 0.85],
            template="plotly_white"
        )

        fig.show()