"""Interaktywna aplikacja Streamlit generująca scenę ze Świętym Mikołajem w Matplotlib."""

import io
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.transforms as transforms
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import streamlit as st


def draw_snowflake(
    ax: Axes,
    cx: float,
    cy: float,
    size: float,
    color: str = "white",
    alpha: float = 0.85,
) -> None:
    """Rysuje geometryczny sześcioramienny płatek śniegu."""
    for angle_deg in (0, 60, 120):
        rad = np.deg2rad(angle_deg)
        dx = size * np.cos(rad)
        dy = size * np.sin(rad)
        ax.plot(
            [cx - dx, cx + dx],
            [cy - dy, cy + dy],
            color=color,
            lw=1.3,
            alpha=alpha,
            zorder=12,
        )


def draw_gift(
    ax: Axes,
    cx: float,
    cy: float,
    w: float,
    h: float,
    angle: float,
    box_color: str,
    ribbon_color: str,
    zorder: float = 3,
) -> None:
    """Rysuje obrócony prezent (prostokąt ze wstążką)."""
    t = transforms.Affine2D().rotate_deg_around(cx, cy, angle) + ax.transData

    box = patches.Rectangle(
        (cx - w / 2, cy - h / 2),
        w,
        h,
        facecolor=box_color,
        edgecolor="#222222",
        linewidth=1,
        zorder=zorder,
        transform=t,
    )
    ribbon_v = patches.Rectangle(
        (cx - w * 0.12, cy - h / 2),
        w * 0.24,
        h,
        facecolor=ribbon_color,
        zorder=zorder + 0.1,
        transform=t,
    )
    ribbon_h = patches.Rectangle(
        (cx - w / 2, cy - h * 0.12),
        w,
        h * 0.24,
        facecolor=ribbon_color,
        zorder=zorder + 0.1,
        transform=t,
    )
    ax.add_patch(box)
    ax.add_patch(ribbon_v)
    ax.add_patch(ribbon_h)


def create_santa_figure(
    coat_color: str = "#d62828",
    sack_color: str = "#8d5524",
    sky_color: str = "#0b1d3a",
    gift_count: int = 3,
    snow_count: int = 75,
    big_flakes_count: int = 9,
    snow_seed: int = 42,
    show_tree: bool = True,
    show_moon: bool = True,
) -> Figure:
    """Tworzy i zwraca obiekt matplotlib Figure ze sceną świąteczną."""
    fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect("equal")
    ax.axis("off")

    suit_edge = (0, 0, 0, 0.28)
    sack_edge = (0, 0, 0, 0.35)

    # 1. Świąteczne tło
    ax.add_patch(patches.Rectangle((0, 0), 10, 10, facecolor=sky_color, zorder=0))

    if show_moon:
        ax.add_patch(
            patches.Circle((1.6, 8.5), 0.95, facecolor="#fff3b0", alpha=0.15, zorder=1)
        )
        ax.add_patch(patches.Circle((1.6, 8.5), 0.62, facecolor="#fff3b0", zorder=1))

    # Śnieżne wzgórza
    ax.add_patch(patches.Ellipse((2.8, 1.1), 11.5, 3.2, facecolor="#d8e8f5", zorder=1))
    ax.add_patch(patches.Ellipse((7.2, 0.8), 12.0, 2.8, facecolor="#f8fbff", zorder=2))

    # Geometryczna choinka
    if show_tree:
        ax.add_patch(
            patches.Rectangle((1.52, 1.75), 0.36, 0.55, facecolor="#6f4e37", zorder=2)
        )
        tree_tiers = [
            [(0.65, 2.25), (2.75, 2.25), (1.70, 3.70)],
            [(0.88, 3.25), (2.52, 3.25), (1.70, 4.60)],
            [(1.12, 4.15), (2.28, 4.15), (1.70, 5.35)],
        ]
        for pts in tree_tiers:
            ax.add_patch(
                patches.Polygon(
                    pts, facecolor="#1b4332", edgecolor="#081c15", linewidth=1.2, zorder=3
                )
            )
        ax.add_patch(
            patches.RegularPolygon(
                (1.70, 5.48),
                numVertices=5,
                radius=0.22,
                facecolor="#fcbf49",
                edgecolor="#f77f00",
                zorder=4,
            )
        )
        ornaments = [
            (1.3, 2.6, "#e63946"),
            (2.1, 2.7, "#fcbf49"),
            (1.7, 3.1, "#4cc9f0"),
            (1.4, 3.6, "#f72585"),
            (2.0, 3.7, "#e63946"),
            (1.7, 4.4, "#fcbf49"),
        ]
        for ox, oy, ocolor in ornaments:
            ax.add_patch(patches.Circle((ox, oy), 0.09, facecolor=ocolor, zorder=4))

    # 2. Worek i prezenty
    gifts_layout = [
        (6.92, 4.22, 0.58, 0.58, 18, "#4361ee", "#fcbf49", 3.0),
        (7.42, 4.28, 0.62, 0.65, -14, "#2a9d8f", "#e63946", 3.0),
        (8.75, 1.80, 0.68, 0.62, 0, "#e63946", "#fcbf49", 5.0),
        (6.48, 1.72, 0.58, 0.52, 7, "#f77f00", "#ffffff", 5.0),
        (8.75, 2.34, 0.50, 0.46, -6, "#7209b7", "#4cc9f0", 5.5),
        (7.18, 4.38, 0.46, 0.46, 3, "#f72585", "#fcbf49", 2.8),
        (8.15, 1.65, 0.54, 0.48, -10, "#3a86ff", "#ffffff", 6.0),
        (3.45, 1.75, 0.62, 0.54, 4, "#2b9348", "#e63946", 5.0),
    ]
    for cx, cy, w, h, angle, box_col, rib_col, z in gifts_layout[:gift_count]:
        draw_gift(
            ax,
            cx=cx,
            cy=cy,
            w=w,
            h=h,
            angle=angle,
            box_color=box_col,
            ribbon_color=rib_col,
            zorder=z,
        )

    ax.add_patch(
        patches.Ellipse(
            (7.75, 2.65),
            width=2.15,
            height=2.25,
            angle=-10,
            facecolor=sack_color,
            edgecolor=sack_edge,
            linewidth=1.5,
            zorder=4,
        )
    )
    ax.add_patch(
        patches.Polygon(
            [(6.95, 3.75), (7.45, 3.70), (7.75, 4.18), (6.72, 4.15)],
            facecolor=sack_color,
            edgecolor=sack_edge,
            linewidth=1.2,
            zorder=4,
        )
    )
    ax.add_patch(
        patches.FancyBboxPatch(
            (6.93, 3.68),
            0.54,
            0.11,
            boxstyle="round,pad=0.02,rounding_size=0.05",
            facecolor="#fcbf49",
            edgecolor="#d97706",
            zorder=6,
        )
    )

    # 3. Postać Świętego Mikołaja
    ax.add_patch(patches.Ellipse((4.75, 1.72), 0.62, 0.34, facecolor="#1d1e22", zorder=3))
    ax.add_patch(patches.Ellipse((5.65, 1.72), 0.62, 0.34, facecolor="#1d1e22", zorder=3))
    ax.add_patch(patches.Rectangle((4.55, 1.80), 0.44, 0.95, facecolor=coat_color, zorder=3))
    ax.add_patch(patches.Rectangle((5.41, 1.80), 0.44, 0.95, facecolor=coat_color, zorder=3))

    # Płaszcz
    ax.add_patch(
        patches.Ellipse(
            (5.20, 3.75),
            width=2.55,
            height=2.65,
            facecolor=coat_color,
            edgecolor=suit_edge,
            linewidth=1.5,
            zorder=4,
        )
    )
    # Białe futerko
    ax.add_patch(patches.Rectangle((5.05, 2.65), 0.30, 2.15, facecolor="white", zorder=5))
    ax.add_patch(
        patches.FancyBboxPatch(
            (3.96, 2.48),
            2.48,
            0.30,
            boxstyle="round,pad=0.04,rounding_size=0.14",
            facecolor="white",
            edgecolor="#e0e0e0",
            zorder=5,
        )
    )

    # Pas ze złotą klamrą
    ax.add_patch(patches.Rectangle((3.95, 3.55), 2.50, 0.28, facecolor="#1d1e22", zorder=6))
    ax.add_patch(
        patches.Rectangle(
            (4.96, 3.50),
            0.48,
            0.38,
            facecolor="none",
            edgecolor="#fcbf49",
            linewidth=4,
            zorder=7,
        )
    )

    # Lewa ręka
    ax.add_patch(
        patches.Polygon(
            [(4.10, 4.35), (3.22, 5.18), (3.46, 5.42), (4.32, 4.68)],
            facecolor=coat_color,
            edgecolor=suit_edge,
            linewidth=1.2,
            zorder=3,
        )
    )
    ax.add_patch(
        patches.Circle((3.34, 5.30), 0.20, facecolor="white", edgecolor="#e0e0e0", zorder=4)
    )
    ax.add_patch(patches.Circle((3.14, 5.50), 0.23, facecolor="#2b9348", zorder=4))

    # Prawa ręka
    ax.add_patch(
        patches.Polygon(
            [(6.20, 4.38), (6.95, 4.08), (6.85, 3.78), (6.05, 4.08)],
            facecolor=coat_color,
            edgecolor=suit_edge,
            linewidth=1.2,
            zorder=5,
        )
    )
    ax.add_patch(
        patches.Circle((6.92, 3.93), 0.19, facecolor="white", edgecolor="#e0e0e0", zorder=6)
    )
    ax.add_patch(patches.Circle((7.12, 3.90), 0.22, facecolor="#2b9348", zorder=7))

    # Głowa i twarz
    ax.add_patch(
        patches.Circle(
            (5.20, 5.45), 0.68, facecolor="#ffcdb2", edgecolor="#e5989b", linewidth=1, zorder=6
        )
    )
    ax.add_patch(
        patches.Circle((4.82, 5.34), 0.11, facecolor="#f4978e", alpha=0.7, zorder=8)
    )
    ax.add_patch(
        patches.Circle((5.58, 5.34), 0.11, facecolor="#f4978e", alpha=0.7, zorder=8)
    )
    ax.add_patch(patches.Circle((4.95, 5.62), 0.07, facecolor="#1d1e22", zorder=9))
    ax.add_patch(patches.Circle((5.45, 5.62), 0.07, facecolor="#1d1e22", zorder=9))
    ax.add_patch(patches.Circle((4.97, 5.64), 0.025, facecolor="white", zorder=10))
    ax.add_patch(patches.Circle((5.47, 5.64), 0.025, facecolor="white", zorder=10))
    ax.add_patch(patches.Circle((5.20, 5.32), 0.13, facecolor="#e63946", zorder=10))

    # Broda i wąsy
    beard_parts = [
        patches.Ellipse(
            (5.20, 4.65), 1.45, 1.25, facecolor="white", edgecolor="#e6e6e6", zorder=7
        ),
        patches.Circle((4.62, 5.05), 0.34, facecolor="white", zorder=7),
        patches.Circle((5.78, 5.05), 0.34, facecolor="white", zorder=7),
        patches.Circle((4.85, 4.42), 0.36, facecolor="white", zorder=7),
        patches.Circle((5.55, 4.42), 0.36, facecolor="white", zorder=7),
        patches.Circle((5.20, 4.22), 0.38, facecolor="white", zorder=7),
    ]
    for part in beard_parts:
        ax.add_patch(part)

    ax.add_patch(
        patches.Ellipse(
            (4.94, 5.15),
            0.56,
            0.22,
            angle=-15,
            facecolor="#f8f9fa",
            edgecolor="#dee2e6",
            zorder=9,
        )
    )
    ax.add_patch(
        patches.Ellipse(
            (5.46, 5.15),
            0.56,
            0.22,
            angle=15,
            facecolor="#f8f9fa",
            edgecolor="#dee2e6",
            zorder=9,
        )
    )

    # Czapka Mikołaja
    ax.add_patch(
        patches.Polygon(
            [(4.48, 5.85), (5.92, 5.85), (6.38, 7.18)],
            facecolor=coat_color,
            edgecolor=suit_edge,
            linewidth=1.5,
            zorder=8,
        )
    )
    ax.add_patch(
        patches.FancyBboxPatch(
            (4.42, 5.75),
            1.56,
            0.28,
            boxstyle="round,pad=0.04,rounding_size=0.14",
            facecolor="white",
            edgecolor="#e0e0e0",
            zorder=10,
        )
    )
    ax.add_patch(
        patches.Circle((6.38, 7.18), 0.22, facecolor="white", edgecolor="#e0e0e0", zorder=10)
    )

    # 4. Płatki śniegu
    rng = np.random.default_rng(snow_seed)
    if snow_count > 0:
        snow_x = rng.uniform(0.2, 9.8, snow_count)
        snow_y = rng.uniform(2.0, 9.8, snow_count)
        snow_sizes = rng.uniform(10, 45, snow_count)
        ax.scatter(
            snow_x,
            snow_y,
            s=snow_sizes,
            color="white",
            alpha=0.65,
            edgecolors="none",
            zorder=11,
        )

    if big_flakes_count > 0:
        base_big_flakes = [
            (0.8, 7.2, 0.18),
            (2.8, 8.8, 0.16),
            (4.1, 8.1, 0.20),
            (5.6, 8.9, 0.17),
            (7.5, 8.3, 0.22),
            (8.9, 7.4, 0.19),
            (9.1, 5.2, 0.18),
            (3.4, 6.6, 0.15),
            (8.2, 6.1, 0.16),
        ]
        flakes_to_draw = base_big_flakes[:big_flakes_count]
        if big_flakes_count > len(base_big_flakes):
            extra_n = big_flakes_count - len(base_big_flakes)
            rng_big = np.random.default_rng(snow_seed + 1)
            for fx, fy, fsize in zip(
                rng_big.uniform(0.5, 9.5, extra_n),
                rng_big.uniform(2.6, 9.5, extra_n),
                rng_big.uniform(0.14, 0.23, extra_n),
            ):
                flakes_to_draw.append((fx, fy, fsize))

        for fx, fy, fsize in flakes_to_draw:
            draw_snowflake(ax, fx, fy, fsize)

    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    return fig


def main() -> None:
    """Uruchamia interfejs użytkownika Streamlit."""
    st.set_page_config(
        page_title="Święty Mikołaj – Matplotlib",
        page_icon="🎅",
        layout="centered",
    )
    st.title("🎅 Geometryczny Święty Mikołaj")

    with st.sidebar:
        st.header("Ustawienia sceny")
        coat_color = st.color_picker("Kolor stroju i czapki", "#d62828")
        sack_color = st.color_picker("Kolor worka na prezenty", "#8d5524")
        sky_color = st.color_picker("Kolor nocnego nieba", "#0b1d3a")

        st.divider()
        st.subheader("Prezenty i śnieg")
        gift_count = st.slider(
            "Liczba prezentów",
            min_value=0,
            max_value=8,
            value=3,
            step=1,
        )
        snow_count = st.slider(
            "Liczba drobnych płatków śniegu",
            min_value=0,
            max_value=300,
            value=75,
            step=5,
        )
        big_flakes_count = st.slider(
            "Liczba geometrycznych śnieżynek",
            min_value=0,
            max_value=25,
            value=9,
            step=1,
        )
        snow_seed = st.number_input(
            "Układ śniegu (seed)",
            min_value=0,
            max_value=9999,
            value=42,
            step=1,
        )

        st.divider()
        st.subheader("Elementy tła")
        show_tree = st.checkbox("Choinka", value=True)
        show_moon = st.checkbox("Księżyc", value=True)

    fig = create_santa_figure(
        coat_color=coat_color,
        sack_color=sack_color,
        sky_color=sky_color,
        gift_count=gift_count,
        snow_count=snow_count,
        big_flakes_count=big_flakes_count,
        snow_seed=int(snow_seed),
        show_tree=show_tree,
        show_moon=show_moon,
    )

    st.pyplot(fig)

    img_buffer = io.BytesIO()
    fig.savefig(img_buffer, format="png", dpi=200, bbox_inches="tight", pad_inches=0)
    img_buffer.seek(0)
    plt.close(fig)

    st.download_button(
        label="📥 Pobierz grafikę (PNG)",
        data=img_buffer,
        file_name="swiety_mikolaj.png",
        mime="image/png",
        use_container_width=True,
    )


if __name__ == "__main__":
    main()
