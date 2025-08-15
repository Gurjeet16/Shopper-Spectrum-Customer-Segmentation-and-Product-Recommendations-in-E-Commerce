# Shopper Spectrum: Customer Segmentation and Product Recommendations in E‑Commerce

This repository contains a Streamlit app and supporting assets for **Shopper Spectrum**, a small end‑to‑end project that:
- Segments customers from RFM features (Recency, Frequency, Monetary) using clustering.
- Recommends similar products using an item–item similarity approach.
- Provides an interactive dashboard to try both features.

> Run locally with: `streamlit run app.py`

---

## Repo structure (suggested)
```
.
├── app.py                     # Streamlit app
├── app_artifacts.pkl          # Trained models, scalers, similarity matrix, etc.
├── online_retail.csv          # (Optional) Source dataset — consider LFS or exclude if large
├── Shopper Spectrum.ipynb     # Notebook used to explore & build artifacts
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting started

### Prerequisites
- Python 3.9+
- Git

### Setup
```bash
# 1) (Optional) create & activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the app
streamlit run app.py
```

## Notes about large files
- GitHub limits individual file size to **100 MB**. If `online_retail.csv` or `app_artifacts.pkl` exceed that, use **Git LFS**:
  ```bash
  git lfs install
  git lfs track "*.csv" "*.pkl"
  git add .gitattributes
  git commit -m "Track large data/artifacts with Git LFS"
  ```
- If you prefer not to version large data files, add them to `.gitignore` and document where to obtain them.

## How it works (high-level)
- **Customer segmentation**: RFM features → log transform/scale → clustering (e.g., K‑Means) → readable cluster names.
- **Product recommendations**: item–item similarity matrix (e.g., cosine similarity over co‑view/ co‑purchase stats) → top‑N similar items.
- The Streamlit UI exposes both via simple forms.

## License
Choose a license (e.g., MIT) or remove this section.