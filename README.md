[README.md](https://github.com/user-attachments/files/35630794/README.md)
# Cyber Crime Data Explorer

A simple Python desktop application for exploring and visualizing state-wise cyber crime data. The project provides a graphical interface to load CSV datasets, view records in tabular form, and generate a chart showing the states with the highest total cyber crime values.

## Project Overview

The **Cyber Crime Data Explorer** is built using Python and Tkinter. It reads cyber crime data from a CSV file, stores the records using MongoDB when a local MongoDB server is available, and automatically uses an in-memory fallback database when MongoDB is unavailable.

The application is intended to make cyber crime data easier to inspect and understand through a simple GUI and graphical visualization.

## Features

- Desktop GUI built with Tkinter
- Load the included cyber crime CSV dataset
- Import another CSV file through the GUI
- Display dataset records in a table
- Refresh the displayed data
- Generate a horizontal bar chart of the Top 10 Cyber Crime States
- Data processing using Pandas and NumPy
- Matplotlib visualization embedded inside the Tkinter window
- Optional MongoDB database integration
- Automatic in-memory fallback when MongoDB is not installed or running

## Technologies Used

- **Python 3**
- **Tkinter** - graphical user interface
- **Pandas** - CSV loading and data manipulation
- **NumPy** - numerical data handling
- **Matplotlib** - data visualization
- **PyMongo / MongoDB** - optional database storage

## Project Structure

```text
CRIME PROJECT/
├── cybercrime_gui.py        # Main Python GUI application
├── cyber-crime-rates.csv    # Cyber crime dataset
└── README.md                 # Project documentation
```

## Dataset

The included `cyber-crime-rates.csv` contains state-wise cyber crime information with the following fields:

- `State`
- `Year_2016`
- `Year_2017`
- `Year_2018`
- `Rate_2018`

The sample dataset contains records for multiple Indian states/regions, including Andhra Pradesh, Assam, Delhi, Gujarat, Karnataka, Kerala, Maharashtra, Rajasthan, Tamil Nadu, and Uttar Pradesh.

## Installation

### 1. Make sure Python is installed

Python 3 is required. Check your installation with:

```bash
python3 --version
```

### 2. Install the required Python packages

```bash
pip install pandas numpy matplotlib pymongo
```

Tkinter is included with many Python installations. If it is unavailable on your system, install/enable Tk support for your Python distribution.

> MongoDB is optional. The application contains a fallback database, so the basic project can still run without a MongoDB server.

## How to Run

Open a terminal inside the project folder and run:

```bash
python3 cybercrime_gui.py
```

The **Cyber Crime Data Explorer** window will open.

## How to Use

1. Run `cybercrime_gui.py`.
2. The application loads the default `cyber-crime-rates.csv` dataset.
3. View the records in the GUI table.
4. Click **Show Plot** to display the Top 10 Cyber Crime States visualization.
5. Click **Refresh** to reload the stored records.
6. Click **Load CSV** to select another compatible CSV dataset from your computer.

## How the Project Works

When the application starts, it checks whether PyMongo and a local MongoDB server are available. If MongoDB is accessible, the dataset is stored in the `cybercrime_db` database under the `records` collection. If MongoDB is unavailable, the program automatically switches to its built-in mock/in-memory database.

Pandas reads and processes the records. Numeric columns are converted into numerical values and missing values are replaced with zero. The program calculates a `Total` value from the numeric columns for each state, sorts the states in descending order, selects the top 10, and displays them using a Matplotlib horizontal bar chart.

## MongoDB Configuration

The default database configuration in `cybercrime_gui.py` is:

```text
MongoDB URI: mongodb://localhost:27017/
Database: cybercrime_db
Collection: records
```

Running MongoDB is not mandatory because the project provides a fallback mode.

## Main Learning Outcomes

This project demonstrates basic concepts of:

- Python GUI development
- CSV data handling
- Data cleaning and manipulation
- Data visualization
- Database connectivity
- MongoDB integration
- Handling optional database availability
- Combining Tkinter, Pandas, and Matplotlib in one application

## Future Improvements

Possible improvements include adding filters for state and year, additional chart types, search functionality, CRUD operations, larger datasets, statistical summaries, and improved GUI styling.

## Author

**Chanika Jaiswal**

GitHub: https://github.com/chanika4545
