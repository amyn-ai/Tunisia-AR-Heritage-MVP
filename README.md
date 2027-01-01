# Tunisia AR Heritage MVP

<div align="center">

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-238636?style=for-the-badge&logo=github&logoColor=white)](https://amyn-ai.github.io/Tunisia-AR-Heritage-MVP/)
![WebAR](https://img.shields.io/badge/WebAR-A--Frame%20%2B%20AR.js-EF2D5E?style=for-the-badge&logo=aframe&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20FR%20%7C%20AR-fbbf24?style=for-the-badge)

**A multilingual WebAR cultural heritage prototype celebrating ancient Tunisian civilizations, accompanied by an interactive Streamlit data visualization dashboard.**

[Open Live Demo](https://amyn-ai.github.io/Tunisia-AR-Heritage-MVP/)

</div>

---

## Overview

This repository brings together two interactive components:

1. **Tunisia AR Tour (`index.html`, `ar.html`)** — A browser-based Augmented Reality MVP built with **A-Frame** and **AR.js**. Visitors can explore a 3D representation of a *Carthage Column* using a standard `hiro` marker and switch seamlessly between **English (`EN`)**, **French (`FR`)**, and **Arabic (`عربي`, RTL)**.
2. **Interactive Spiral Dashboard (`streamlit_app.py`)** — A customizable **Streamlit** and **Altair** web app featuring dynamic point count, turn count, and color palette controls.

## Features

### WebAR Experience
- **Multilingual UI:** Instant switching between English, French, and Arabic with automatic RTL layout handling.
- **Marker-Based AR:** Uses A-Frame `1.3.0` and AR.js webcam tracking (`hiro` marker preset) with zero app installation required.
- **Modern Floating Info Card:** Glassmorphic overlay displaying historical monument context over the live camera feed.

### Streamlit Dashboard
- **Adjustable Geometry:** Real-time sliders for spiral point count (`1–10,000`) and turns (`1–300`).
- **Palette Selector:** Switch between `plasma`, `viridis`, `magma`, `inferno`, and `cividis` color schemes.

## Project Structure

```text
Tunisia-AR-Heritage-MVP/
├── index.html          # Multilingual landing page (EN / FR / AR)
├── ar.html             # A-Frame + AR.js webcam AR scene & info card
├── streamlit_app.py    # Interactive Streamlit + Altair visualization dashboard
├── requirements.txt    # Python dependencies (altair, pandas, streamlit)
└── .devcontainer/      # Dev container configuration for quick setup
```

## Running Locally

### 1. Run the WebAR Prototype
Serve the directory over HTTPS or `localhost` (required by browsers for webcam access):

```bash
git clone https://github.com/amyn-ai/Tunisia-AR-Heritage-MVP.git
cd Tunisia-AR-Heritage-MVP
python -m http.server 8000
```

Open `http://localhost:8000` in your browser, select a language, click **Start AR Experience**, and point your webcam at a printed or on-screen `hiro` marker.

### 2. Run the Streamlit Dashboard

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Roadmap

- Add additional Tunisian heritage sites and monuments.
- Replace geometric placeholder meshes with detailed 3D GLTF/GLB models.
- Expand historical audio and multilingual storytelling.

## Author

Created and maintained by **[Amyn Othmen](https://github.com/amyn-ai)**.
