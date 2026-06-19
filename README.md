# Autonomous Zonalization & AQI Forecasting System

## Overview
This project is a Next-Generation IoT & Machine Learning Framework designed for Urban Health Resilience. 

Traditional Air Quality Index (AQI) monitoring systems are highly expensive, rely on sparse monitoring stations, and provide generalized city-level averages. Because air quality fluctuates drastically from street to street and hour to hour, citizens often receive delayed or inaccurate pollution alerts. 

This system solves that problem by deploying a low-cost, intelligent environmental monitoring architecture that delivers real-time, hyperlocal AQI monitoring, zonal pollution analysis, and predictive 15-day forecasting. 

## Key Features
* **Hyperlocal AQI Intelligence:** Real-time monitoring designed to capture localized pollution variations across different urban zones.
* **Sensor Compensation Mechanism:** Automatically corrects MQ135 sensor drift caused by temperature and humidity fluctuations, preventing false AQI spikes and ensuring highly stable readings.
* **15-Day Predictive Forecasting:** Utilizes a Random Forest machine learning model to predict future pollution patterns, enabling early warnings for hazardous days.
* **Interactive Visualization:** A live Streamlit dashboard featuring interactive heatmaps, trend analysis, and zonal mapping with color-coded safety indicators (Green/Safe, Orange/Moderate, Red/Hazardous).

## System Architecture & Data Pipeline
1. **Data Collection:** ESP32 microcontrollers gather real-time environmental signals (CO2, smoke, benzene, temperature, humidity) using MQ135 and DHT11 sensors.
2. **Environmental Correction:** Raw sensor data is ingested and adjusted using temperature/humidity compensation logic.
3. **Pollutant Estimation & Standardization:** Values are estimated and converted into a standardized AQI scale using EPA formulas.
4. **Machine Learning Forecasting:** The cleaned data pipeline feeds historical AQI data, lag features, and rolling averages into a Random Forest model for future prediction.

## Tech Stack
* **Hardware:** ESP32 (Dual-core microcontroller with WiFi), MQ135 Sensor (Air impurities), DHT11 Sensor (Temperature & Humidity).
* **Machine Learning:** Random Forest Regressor.
* **Feature Engineering:** Lag features (previous AQI values), rolling averages.
* **Frontend/Dashboard:** Streamlit.

## Contributors
Developed by Aditi, Tejaswini, Parth, and Yash.

## Setup & Execution
1. Clone the repository:
   ```bash
   git clone [https://github.com/ParthSawantdebug/aqi-dimensionality-reduction.git](https://github.com/ParthSawantdebug/aqi-dimensionality-reduction.git)
