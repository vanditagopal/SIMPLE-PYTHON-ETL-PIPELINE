# 🧠 Simple ETL Pipeline — Universities Data (API → SQLite)

This project demonstrates a **Simple ETL (Extract, Transform, Load) Pipeline** built entirely in Python.  
It fetches live data from the **Hipolabs Universities API**, filters and transforms the dataset, and loads it into a **SQLite database** for further analysis.

---

## 🚀 **Project Overview**

The goal of this project is to simulate a **real-world ETL process** — extracting data from a public API, cleaning and transforming it, and storing it in a structured database format.

### 🔹 Technologies & Concepts Used
- **Python** for scripting the entire pipeline
- **Requests** for API calls with retry logic and timeout handling
- **Pandas** for data transformation and cleaning
- **SQLAlchemy** for loading structured data into SQLite
- **Exception handling**, **logging**, and **robust retry strategies** to ensure data reliability

---

## 🧩 **Pipeline Breakdown**

### 🏗️ Extract
- Retrieves university data from the [Hipolabs Universities API](http://universities.hipolabs.com/).
- Implements a **retry mechanism** using `urllib3` and `HTTPAdapter` to handle transient network errors.
- Includes a **fallback mechanism** to fetch data from a different country if the main API call fails.
- Streams API responses to prevent memory overload.

```python
data = extract()
