# Milan Sharing Mobility Analysis (2011–2025)

Interactive multi-dashboard Tableau project (**1200x800**, *Entire View*) analyzing Milan's urban sharing mobility demand, fleet evolution, and operating models across Bike Sharing, Car Sharing, Scooter Sharing, and E-Scooters (2011–2025).

## Tableau Public & Files
- **Live Dashboard:** <https://public.tableau.com/views/MilanSharingMobilityAnalysis2011-2025/MilanSharingMobilityTrendsIntensityTrajectories?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link>
- **Analytical Report:** [Read the Full Analytical Report](REPORT.md)
- **Workbook:** `Milan Sharing Mobility Analysis (2011-2025).twbx`
- **Datasets & Cleaning Script:**
  - `sharing_services.csv` — Raw dataset (Italian schema)
  - `sharing_services_clean_en.csv` — Cleaned and standardized English dataset used in Tableau
  - `scripts/Cleaning_sharing.py` — Python (`pandas`) data preparation and quality-tagging script

## Dashboard Previews

### 01. Milan Sharing Mobility: Demand & Operating Models
![Demand & Operating Models](01_Demand%20%26%20Operating%20Model.png)

### 02. Milan Sharing Mobility: Trends, Intensity & Trajectories
![Trends, Intensity & Trajectories](02_Trends%2C%20Intensity%20%26%20Trajectories.png)

## Data Preparation & Visual Standards
- **Data Cleaning (`scripts/Cleaning_sharing.py`):** Standardized service types (`Bike Sharing`, `Car Sharing`, `Scooter Sharing`, `E-Scooters`), operating models (`Free Floating`, `Station Based`, `Free Floating + Station Based`), and 20 translated indicators, adding `has_note` and `data_quality` flags (`Standard`, `Partial Coverage/Period`, `Estimated`).
- **Dashboard Architecture:**
  - **Dashboard 1 (`Demand & Operating Models`):** Historical daily rentals by service (`2011–2025`), stacked comparison by operating model, and operating model percentage share.
  - **Dashboard 2 (`Trends, Intensity & Trajectories`):** Multi-year indicator trend lines, Service × Year heatmap matrix, and key-year slope trajectory (`2017–2025`).
- **Layout & Filtering:** Fixed `1200x800` canvas with synchronized single-value dropdown filters (`Year` and `Indicator`) to prevent cross-metric aggregation.
