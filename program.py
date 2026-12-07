!pip install -q streamlit

# import io
# import random
# from PIL import Image, ImageDraw
import streamlit as st

st.set_page_config(page_title="Mikołaj na kominie", page_icon="🎅", layout="centered")

st.title("🎅 Mikołaj na kominie — generator")
st.caption("Interaktywna scena rysowana za pomocą biblioteki Pillow.")

# Panel boczny
st.sidebar.header("Ustawienia sceny")
width = st.sidebar.slider("Szerokość (px)", min_value=400, max_value=1000, value=600, step=50)
height = st.sidebar.slider("Wysokość (px)", min_value=350, max_value=800, value=500, step=50)
seed = st.sidebar.number_input("Ziarno losowości (seed)", min_value=0, max_value=999999, value=42, step=1)
snow_count = st.sidebar.slider("Liczba płatków śniegu", min_value=0, max_value=400, value=140, step=10)
skin_color = st.sidebar.color_picker("Kolor skóry Mikołaja", value="#ffcdb2")
presents_count = st.sidebar.slider("Liczba prezentów na dachu", min_value=0, max_value=10, value=3, step=1)
show_sack = st.sidebar.checkbox("Pokaż worek z prezentami", value=True)
sky_color = st.sidebar.color_picker("Kolor nieba", value="#0b192c")

def draw_santa_scene(w: int, h: int, rng_seed: int, snow_flakes: int, with_sack: bool, bg_color: str, santa_skin: str, num_presents: int) -> Image.Image:
  img = Image.new("RGB", (w, h), bg_color)
  draw = ImageDraw.Draw(img)
  rng = random.Random(rng_seed)

  # Proporcje
  sx_scale = w / 600.0
  sy_scale = h / 500.0

  # 1. Księżyc i gwiazdy
  mx1, my1 = int(460 * sx_scale), int(40 * sy_scale)
  mx2, my2 = int(530 * sx_scale), int(110 * sy_scale)
  draw.ellipse((mx1, my1, mx2, my2), fill="#fff3b0")

  star_area_y = int(260 * sy_scale)
  for _ in range(90):
    x = rng.randint(0, max(1, w - 1))
    y = rng.randint(0, max(1, star_area_y))
    r = rng.randint(1, 2)
    draw.ellipse((x - r, y - r, x + r, y + r), fill="#ffffff")

  # 2. Dach domu + warstwa śniegu
  roof_poly = [
      (0, int(310 * sy_scale)),
      (int(300 * sx_scale), int(170 * sy_scale)),
      (w, int(310 * sy_scale)),
      (w, h),
      (0, h),
  ]
  snow_roof_poly = [
      (0, int(305 * sy_scale)),
      (int(300 * sx_scale), int(165 * sy_scale)),
      (w, int(305 * sy_scale)),
      (w, int(325 * sy_scale)),
      (int(300 * sx_scale), int(185 * sy_scale)),
      (0, int(325 * sy_scale)),
  ]
  draw.polygon(roof_poly, fill="#3b2f2f")
  draw.polygon(snow_roof_poly, fill="#f0f8ff")

  # 3. Ceglany komin
  cx1, cy1 = int(340 * sx_scale), int(130 * sy_scale)
  cx2, cy2 = int(430 * sx_scale), int(265 * sy_scale)
  draw.rectangle((cx1, cy1, cx2, cy2), fill="#9e3b2b", outline="#5c1d14", width=3)
  draw.rectangle((cx1 - 6, cy1 - 8, cx2 + 6, cy1 + 8), fill="#ffffff")

  step_y = max(8, int(18 * sy_scale))
  for y in range(cy1 + max(6, int(14 * sy_scale)), cy2, step_y):
    draw.line((cx1, y, cx2, y), fill="#5c1d14", width=2)

  # 4. Mikołaj przy kominie
  sx = int(255 * sx_scale)
  sy = int(165 * sy_scale)

  # Tułów
  draw.ellipse(
      (sx - int(35 * sx_scale), sy + int(45 * sy_scale), sx + int(35 * sx_scale), sy + int(125 * sy_scale)),
      fill="#d62828",
      outline="#780000",
      width=2,
  )
  # Pas
  draw.rectangle(
      (sx - int(33 * sx_scale), sy + int(80 * sx_scale), sx + int(33 * sx_scale), sy + int(92 * sy_scale)),
      fill="#222222",
  )
  draw.rectangle(
      (sx - int(8 * sx_scale), sy + int(78 * sx_scale), sx + int(8 * sx_scale), sy + int(94 * sy_scale)),
      fill="#ffd166",
  )

  # Głowa i broda
  draw.ellipse(
      (sx - int(20 * sx_scale), sy + int(10 * sy_scale), sx + int(20 * sx_scale), sy + int(50 * sy_scale)),
      fill=santa_skin,
  )
  draw.ellipse(
      (sx - int(24 * sx_scale), sy + int(30 * sy_scale), sx + int(24 * sx_scale), sy + int(68 * sy_scale)),
      fill="#ffffff",
  )
  draw.ellipse(
      (sx - int(7 * sx_scale), sy + int(22 * sy_scale), sx - int(3 * sx_scale), sy + int(26 * sy_scale)),
      fill="#111111",
  )
  draw.ellipse(
      (sx + int(3 * sx_scale), sy + int(22 * sy_scale), sx + int(7 * sx_scale), sy + int(26 * sy_scale)),
      fill="#111111",
  )

  # Czapka Mikołaja
  hat_poly = [
      (sx - int(22 * sx_scale), sy + int(18 * sy_scale)),
      (sx, sy - int(25 * sy_scale)),
      (sx + int(22 * sx_scale), sy + int(18 * sy_scale)),
  ]
  draw.polygon(hat_poly, fill="#d62828")
  draw.rectangle(
      (sx - int(24 * sx_scale), sy + int(13 * sy_scale), sx + int(24 * sx_scale), sy + int(23 * sy_scale)),
      fill="#ffffff",
  )
  draw.ellipse(
      (sx - int(6 * sx_scale), sy - int(31 * sy_scale), sx + int(6 * sx_scale), sy - int(19 * sy_scale)),
      fill="#ffffff",
  )

  # Worek z prezentami obok Mikołaja
  if with_sack:
    draw.ellipse(
        (sx - int(95 * sx_scale), sy + int(65 * sy_scale), sx - int(35 * sx_scale), sy + int(125 * sy_scale)),
        fill="#c68b59",
        outline="#7f4f24",
        width=2,
    )

  # Prezenty stojące na dachu
  gift_colors = ["#e76f51", "#2a9d8f", "#e9c46a", "#f4a261", "#a8dadc", "#457b9d"]
  ribbon_colors = ["#e63946", "#ffffff", "#f1faee", "#1d3557", "#ffb703"]
  for i in range(num_presents):
    # Rozmieszczenie prezentów po lewej stronie dachu
    g_w = int(24 * sx_scale)
    g_h = int(24 * sy_scale)
    g_x = int((50 + i * 32) * sx_scale)
    # Obliczenie wysokości dachu w danym punkcie x (dach od 0 do 300 idzie w górę)
    roof_y = int((310 - (140 * (g_x / (300 * sx_scale)))) * sy_scale) if g_x < 300 * sx_scale else int(170 * sy_scale)
    g_y = roof_y - g_h
    
    # Korpus prezentu
    p_col = gift_colors[i % len(gift_colors)]
    r_col = ribbon_colors[i % len(ribbon_colors)]
    draw.rectangle((g_x, g_y, g_x + g_w, g_y + g_h), fill=p_col, outline="#1d3557", width=1)
    
    # Wstążka pozioma i pionowa
    rib_w = max(2, int(4 * sx_scale))
    draw.rectangle((g_x + g_w//2 - rib_w//2, g_y, g_x + g_w//2 + rib_w//2, g_y + g_h), fill=r_col)
    draw.rectangle((g_x, g_y + g_h//2 - rib_w//2, g_x + g_w, g_y + g_h//2 + rib_w//2), fill=r_col)

  # 5. Padający śnieg
  for _ in range(snow_flakes):
    x = rng.randint(0, max(1, w - 1))
    y = rng.randint(0, max(1, h - 1))
    r = rng.randint(1, 3)
    draw.ellipse((x - r, y - r, x + r, y + r), fill="#ffffff")

  return img

image = draw_santa_scene(width, height, int(seed), snow_count, show_sack, sky_color, skin_color, presents_count)
st.image(image, caption="Wygenerowana scena", use_container_width=True)

buf = io.BytesIO()
image.save(buf, format="PNG")
st.download_button(
    label="📥 Pobierz obrazek (PNG)",
    data=buf.getvalue(),
    file_name="mikolaj_na_kominie.png",
    mime="image/png",
)
