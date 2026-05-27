⬡ RISKWATCH — Political Risk Monitor

Real-time political conflict intelligence dashboard for South America, powered by ACLED data.

Overview
RiskWatch is a command-center-style dashboard that transforms raw conflict event data from ACLED into actionable political risk intelligence. It covers 12 South American countries and provides a composite risk index, temporal signal analysis, a choropleth conflict map, and event-type breakdowns — all in a dark HUD aesthetic designed for real monitoring scenarios.
Built as part of a political risk analysis project (Misión 2).

Screenshots

(Add screenshots here once deployed — grab them from your Streamlit Cloud URL)


Features

Composite Risk Index — weighted score (0–100) per country combining event volume, fatalities, and year-over-year variation
Signal Timeline — weekly event/fatality time series with 4-week moving average
Conflict Intensity Map — dark choropleth map with HUD color scale (low → cyan → amber → critical red)
Event Type Breakdown — stacked bar chart decomposing conflict by type per country
Dynamic filters — country, year range, and event type selection via sidebar
CSV export — raw filtered data and risk index downloadable in one click
Command Center UI — grid overlay, glow accents, pulse indicators, corner brackets, monospace typography


Risk Index Methodology
The composite risk score is calculated per country using three normalized indicators:
RISK = 0.40 × Events_norm + 0.40 × Fatalities_norm + 0.20 × ΔYoY_norm
ComponentWeightDescriptionEvents40%Total conflict events in selected periodFatalities40%Total registered casualtiesΔYoY20%Year-over-year % change in events
All components are min-max normalized (0–100) across the selected countries. A score of 0 means lowest risk in the selection; 100 means highest.
Alert thresholds:
RangeStatus0 – 39🟢 NOMINAL40 – 69🟡 ELEVATED70 – 100🔴 CRITICAL

Data Source
ACLED — Armed Conflict Location & Event Data
https://acleddata.com
The dataset used covers Latin America and the Caribbean, aggregated by week. Expected columns:
ColumnTypeDescriptionWEEKDateWeek of the eventREGIONStringGeographic regionCOUNTRYStringCountry nameADMIN1StringAdministrative division (city/province)EVENT_TYPEStringMain event categorySUB_EVENT_TYPEStringEvent subcategoryEVENTSIntegerNumber of eventsFATALITIESIntegerNumber of casualtiesPOPULATION_EXPOSUREIntegerExposed populationDISORDER_TYPEStringDisorder classificationIDIntegerRecord identifierCENTROID_LATITUDEFloatLatitude centroidCENTROID_LONGITUDEFloatLongitude centroid

Countries Covered
Argentina · Bolivia · Brazil · Chile · Colombia · Ecuador · Guyana · Paraguay · Peru · Suriname · Uruguay · Venezuela

Tech Stack
LibraryPurposeStreamlitWeb app frameworkPlotlyInteractive charts and choropleth mapPandasData processingOpenPyXLExcel file reading

Local Setup
Requirements: Python 3.10+
bash# 1. Clone the repo
git clone https://github.com/juanmaARG16/riskwatch.git
cd riskwatch

# 2. Create a virtual environment (recommended)
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
The app opens at http://localhost:8501.

Note: The ACLED data file (Latin-America-the-Caribbean_aggregated_data_up_to_week_of-2026-05-09.xlsx) must be present in the root of the repository. Download it from acleddata.com if needed.


Project Structure
riskwatch/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── Latin-America-the-Caribbean_aggregated_data_up_to_week_of-2026-05-09.xlsx
                                    # ACLED source data

Deployment
This app is deployed on Streamlit Community Cloud.
To deploy your own instance:

Fork this repository
Go to share.streamlit.io
Connect your GitHub account
Select this repo → main branch → app.py
Click Deploy


Configuration
All visual constants are defined at the top of app.py for easy customization:
pythonCYAN   = '#00d4ff'   # Primary HUD accent
GREEN  = '#00ff9f'   # OK / nominal status
AMBER  = '#ffb800'   # Elevated alert
RED    = '#ff2d3b'   # Critical alert
Risk thresholds can be adjusted in the risk_color() function and the KPI card logic.

License
MIT — free to use, modify, and distribute with attribution.

Author
Juan Manuel Huete · @juanmaARG16
Data source: ACLED © Armed Conflict Location & Event Data