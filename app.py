import io
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import streamlit as st

st.set_page_config(
    page_title="Wesołych Świąt!",
    page_icon="🎅",
    layout="centered",
)

st.title("🎅 Świąteczny Mikołaj w Pythonie")
st.caption("Scena narysowana w Matplotlib i osadzona w Streamlit")

# Panel boczny z prostymi opcjami
with st.sidebar:
    st.header("Ustawienia sceny")
    greeting = st.text_input("Napis u góry", value="Wesolych Swiat!")
    text_color = st.color_picker("Kolor napisu", value="#F2CC00")
    star_count = st.slider("Liczba gwiazdek", min_value=0, max_value=250, value=120, step=10)
    seed = st.number_input("Ziarno losowości (seed)", min_value=0, max_value=9999, value=42, step=1)
    show_table = st.checkbox("Pokaż stolik z mlekiem i ciastkami", value=True)


def build_scene(title_text: str, title_color: str, n_stars: int, random_seed: int, with_table: bool):
    fig, ax = plt.subplots(figsize=(8, 8.5), dpi=120)
    bg_color = "#081A33"
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 106)
    ax.set_aspect("equal")
    ax.axis("off")

    # 1. Księżyc i poświata w prawym górnym rogu
    moon_center = (83, 84)
    ax.add_patch(patches.Circle(moon_center, 20, facecolor="#14263D", edgecolor="none", zorder=1))
    ax.add_patch(patches.Circle(moon_center, 15.5, facecolor="#3A4244", edgecolor="#6E6A46", linewidth=0.8, zorder=1))
    ax.add_patch(patches.Circle(moon_center, 11.2, facecolor="#E8C96B", edgecolor="none", zorder=1))

    # 2. Gwiazdki na niebie
    if n_stars > 0:
        rng = np.random.default_rng(int(random_seed))
        star_x = rng.uniform(2, 98, n_stars)
        star_y = rng.uniform(2, 96, n_stars)
        star_sizes = rng.choice([12, 22, 45, 85], size=n_stars, p=[0.35, 0.35, 0.2, 0.1])
        star_alphas = rng.uniform(0.35, 1.0, n_stars)

        for x, y, s, a in zip(star_x, star_y, star_sizes, star_alphas):
            ax.scatter(x, y, s=s, marker="*", color="#DCE6F2", alpha=a, edgecolors="none", zorder=2)

    # 3. Napis u góry
    ax.text(
        50,
        101.5,
        title_text,
        color=title_color,
        fontsize=24,
        fontweight="bold",
        ha="center",
        va="center",
        family="sans-serif",
        zorder=10,
    )

    # 4. Worek Świętego Mikołaja (po lewej)
    sack_main = patches.Ellipse((27, 41), width=22, height=26, angle=25, facecolor="#856556", edgecolor="none", zorder=3)
    sack_top = patches.Circle((31, 48), radius=5.5, facecolor="#856556", edgecolor="none", zorder=3)
    sack_tie = patches.Rectangle((27, 46.5), width=9.5, height=1.8, angle=14, facecolor="#F2CC00", edgecolor="none", zorder=4)
    ax.add_patch(sack_main)
    ax.add_patch(sack_top)
    ax.add_patch(sack_tie)

    # 5. Nogi i buty Mikołaja
    ax.add_patch(patches.Rectangle((38, 12), width=6.5, height=11, facecolor="#C41E1E", edgecolor="none", zorder=3))
    ax.add_patch(patches.Rectangle((55.5, 12), width=6.5, height=11, facecolor="#C41E1E", edgecolor="none", zorder=3))
    ax.add_patch(patches.Ellipse((41.2, 12), width=10.5, height=4.2, facecolor="#181818", edgecolor="none", zorder=4))
    ax.add_patch(patches.Ellipse((58.8, 12), width=10.5, height=4.2, facecolor="#181818", edgecolor="none", zorder=4))

    # 6. Tułów i ramiona Mikołaja
    body = patches.Ellipse((50, 38), width=44, height=34, facecolor="#C41E1E", edgecolor="none", zorder=4)
    left_arm = patches.Ellipse((31, 41), width=14, height=7.5, angle=32, facecolor="#C41E1E", edgecolor="none", zorder=4)
    right_arm = patches.Ellipse((69, 41), width=14, height=7.5, angle=-32, facecolor="#C41E1E", edgecolor="none", zorder=4)
    ax.add_patch(body)
    ax.add_patch(left_arm)
    ax.add_patch(right_arm)

    # Rękawice
    ax.add_patch(patches.Circle((25.5, 47.5), radius=4.2, facecolor="#181818", edgecolor="none", zorder=5))
    ax.add_patch(patches.Circle((74.5, 47.5), radius=4.2, facecolor="#181818", edgecolor="none", zorder=5))

    # 7. Dolny biały pas futra na płaszczu
    fur_bottom = patches.FancyBboxPatch(
        (28.5, 19.5),
        width=43,
        height=4.8,
        boxstyle="round,pad=0.3,rounding_size=1.2",
        facecolor="#EFEFEF",
        edgecolor="none",
        zorder=5,
    )
    ax.add_patch(fur_bottom)

    # 8. Czarny pas i złota klamra
    ax.add_patch(patches.Rectangle((29.5, 33.5), width=41, height=4.2, facecolor="#181818", edgecolor="none", zorder=5))
    buckle_outer = patches.Rectangle((44.5, 30.2), width=11, height=10.8, facecolor="#F2CC00", edgecolor="none", zorder=6)
    buckle_inner = patches.Rectangle((46.4, 32.1), width=7.2, height=7.0, facecolor="#C41E1E", edgecolor="none", zorder=6)
    ax.add_patch(buckle_outer)
    ax.add_patch(buckle_inner)

    # 9. Twarz, nosek i broda
    face = patches.Circle((50, 56), radius=5.2, facecolor="#F7C5B8", edgecolor="none", zorder=6)
    ax.add_patch(face)

    ax.add_patch(patches.Circle((48.1, 56.8), radius=0.65, facecolor="#181818", edgecolor="none", zorder=7))
    ax.add_patch(patches.Circle((51.9, 56.8), radius=0.65, facecolor="#181818", edgecolor="none", zorder=7))
    ax.add_patch(patches.Ellipse((50, 55.3), width=2.4, height=1.6, facecolor="#E06D6D", edgecolor="none", zorder=7))

    beard_puffs = [
        (45.5, 55.5, 2.5), (54.5, 55.5, 2.5),
        (46.0, 52.5, 2.8), (54.0, 52.5, 2.8), (50.0, 52.5, 2.6),
        (46.5, 49.0, 3.0), (53.5, 49.0, 3.0), (50.0, 49.0, 3.2),
        (47.2, 45.2, 3.1), (52.8, 45.2, 3.1), (50.0, 45.0, 3.3),
        (48.5, 41.5, 2.8), (51.5, 41.5, 2.8), (50.0, 40.5, 2.7),
    ]
    for bx, by, br in beard_puffs:
        ax.add_patch(patches.Circle((bx, by), radius=br, facecolor="#FFFFFF", edgecolor="none", zorder=7))

    ax.add_patch(patches.Ellipse((48.3, 53.8), width=3.6, height=1.5, angle=15, facecolor="#F5F5F5", edgecolor="none", zorder=8))
    ax.add_patch(patches.Ellipse((51.7, 53.8), width=3.6, height=1.5, angle=-15, facecolor="#F5F5F5", edgecolor="none", zorder=8))

    # 10. Czapka Mikołaja
    hat_poly = patches.Polygon([[45.5, 60.0], [50.5, 67.5], [55.2, 59.5]], closed=True, facecolor="#C41E1E", edgecolor="none", zorder=7)
    ax.add_patch(hat_poly)

    hat_rim = [
        (45.5, 59.8, 2.1), (47.5, 60.2, 2.2), (49.5, 60.4, 2.2),
        (51.5, 60.2, 2.2), (53.5, 59.8, 2.1), (55.2, 59.4, 2.0),
    ]
    for hx, hy, hr in hat_rim:
        ax.add_patch(patches.Circle((hx, hy), radius=hr, facecolor="#FFFFFF", edgecolor="none", zorder=8))

    ax.add_patch(patches.Circle((55.5, 59.5), radius=2.1, facecolor="#FFFFFF", edgecolor="none", zorder=8))

    # 11. Stolik z mlekiem i ciastkami (po prawej)
    if with_table:
        ax.add_patch(patches.Rectangle((74.2, 12), width=1.6, height=8.5, facecolor="#5C3D2E", edgecolor="none", zorder=3))
        ax.add_patch(patches.Rectangle((83.2, 12), width=1.6, height=8.5, facecolor="#5C3D2E", edgecolor="none", zorder=3))
        ax.add_patch(patches.Ellipse((79.5, 20.8), width=13.5, height=3.2, facecolor="#5C3D2E", edgecolor="none", zorder=4))

        ax.add_patch(patches.Ellipse((77.2, 21.3), width=6.8, height=1.7, facecolor="#DCE6EC", edgecolor="none", zorder=5))
        for cx, cy in [(75.8, 22.0), (78.6, 22.1)]:
            ax.add_patch(patches.Circle((cx, cy), radius=1.55, facecolor="#7A5644", edgecolor="none", zorder=6))
            for dx, dy in [(-0.4, 0.2), (0.3, -0.3), (0.1, 0.4)]:
                ax.add_patch(patches.Circle((cx + dx, cy + dy), radius=0.28, facecolor="#3B251B", edgecolor="none", zorder=7))

        ax.add_patch(patches.Rectangle((81.5, 21.3), width=3.2, height=5.2, facecolor="#E8EEF2", alpha=0.45, edgecolor="none", zorder=5))
        ax.add_patch(patches.Rectangle((81.7, 21.5), width=2.8, height=4.2, facecolor="#FFFFFF", edgecolor="none", zorder=6))

    plt.tight_layout(pad=0.1)
    return fig


fig = build_scene(greeting, text_color, star_count, seed, show_table)
st.pyplot(fig, use_container_width=True)

# Przycisk do pobrania obrazka PNG
buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=150, facecolor=fig.get_facecolor())
buf.seek(0)

st.download_button(
    label="⬇️ Pobierz obrazek (PNG)",
    data=buf,
    file_name="mikolaj.png",
    mime="image/png",
)
plt.close(fig)