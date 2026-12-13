# Milan Sharing Mobility Analysis (2011–2025) — Analytical Report

## 1. Executive Summary
This report presents an exploratory and longitudinal analysis of Milan's urban sharing mobility ecosystem from **2011 to 2025**, developed through an interactive two-dashboard workbook on **Tableau Public** (`Milan Sharing Mobility Analysis (2011-2025).twbx`).

Using standardized municipal mobility records (`sharing_services_clean_en.csv`, derived from `sharing_services.csv` via `scripts/Cleaning_sharing.py`), the project evaluates demand evolution, operating model distribution, fleet expansion, and multi-year trajectories across four core mobility verticals: **Bike Sharing**, **Car Sharing**, **Scooter Sharing**, and **E-Scooters**.

> **Data & Methodology Note:** The raw Italian dataset was cleaned, standardized, and translated into English using Python (`pandas`), mapping 20 distinct operational and demand indicators and flagging records with partial-year coverage or estimated values (`has_note`, `data_quality`).

---

## 2. Dashboard Architecture (2 Views)

### Dashboard 1 — Milan Sharing Mobility: Demand & Operating Models
* **Focus:** Long-term rental demand evolution, operating model breakdown by service, and overall market share between free-floating and station-based systems.
* **Visualizations & Key Questions Addressed:**
  * **Average Daily Rentals by Service Type (`2011–2025`):** How has daily usage evolved over 15 years across Bike Sharing, Car Sharing, Scooter Sharing, and E-Scooters, including the 2020 contraction and subsequent micromobility surge?
  * **Daily Rentals by Service & Operating Model:** Which services rely exclusively on `Free Floating` models versus `Station Based` infrastructure for a selected year and indicator?
  * **Share by Operating Model:** What percentage of the selected indicator is captured by free-floating fleets compared to station-based docks?

### Dashboard 2 — Milan Sharing Mobility: Trends, Intensity & Trajectories
* **Focus:** Multi-year indicator dynamics, cross-service intensity comparisons, and medium-term structural trajectories (`2017–2025`).
* **Visualizations & Key Questions Addressed:**
  * **Service Type Trends by Indicator:** How do individual metrics (e.g., total fleet size, electric vehicles, annual mileage, registered users, and daily rentals) evolve year over year across services?
  * **Heatmap by Service & Year:** Which service-year combinations concentrate peak intensity for the active indicator?
  * **Comparison by Service Type (`2017–2025` Slope Trajectory):** How has the relative ranking and scale of each sharing vertical shifted between pre-micromobility expansion (`2017`), the pandemic shock (`2020`), and recent maturity (`2025`)?

---

## 3. Key Insights & Urban Mobility Takeaways
* **Structural Diversification Beyond Early Station-Based Bike Sharing:** After early growth driven by station-based bike sharing (`2011–2013`) and the rapid entry of free-floating car sharing (`2014–2018`), Milan's mobility mix diversified significantly with moped/scooter sharing (`2019`) and e-scooters (`2020–2025`), pushing total daily rentals past 40,000 in peak years.
* **Resilience & Rebound Post-2020:** While 2020 recorded a sharp drop across traditional car and bike sharing, the rapid adoption of e-scooters and the subsequent recovery of bike sharing drove total daily demand back above pre-pandemic peaks by `2023–2025`.
* **Dominance of Free-Floating Operations:** Across modern sharing verticals (car sharing, e-scooters, scooter sharing, and part of bike sharing), the `Free Floating` model accounts for the majority of active vehicles and daily trips, while `Station Based` operations remain anchored to traditional docked bike sharing.
* **Metric-Specific Filtering Integrity:** Because the dataset combines heterogeneous units in a single `value` column (daily rentals, fleet counts, annual kilometers, subscribers, and stations), single-value `Indicator` filters are enforced across views to prevent cross-metric aggregation.

---

## 4. Limitations & Next Steps
* **Limitations:** Several records include partial operational periods (e.g., mid-year service launches or suspensions) or estimated figures documented in the original `note` field; additionally, annual granularity does not capture intra-year seasonality or neighborhood-level spatial density.
* **Next Steps:** Incorporate monthly or district-level (NIL) spatial data to map fleet distribution across Milan, normalize daily rentals by active fleet size (utilization rate / trips per vehicle per day), and expand electric-vs-combustion fleet transition tracking.
