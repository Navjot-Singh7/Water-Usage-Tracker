# 💧 Water Usage Tracker

A practical mobile application that automates daily water meter readings and consumption tracking, eliminating manual calculations and paper records.

*🚀 Built to solve real-world water monitoring needs - transforming manual meter reading into digital convenience*

## ✨ Features

- **Automated Usage Tracking** - Input current meter value to instantly calculate water consumption
- **Smart Calculations** - Automatically computes usage since last reading
- **Complete History** - View all past readings with timestamps in chronological order
- **Local Data Storage** - SQLite database ensures privacy and offline functionality
- **Error Handling** - Validates inputs and gracefully handles edge cases
- **Clean Material Design** - Dark theme interface optimized for daily use

## 🛠️ Tech Stack

- **Python 3** - Core programming language
- **KivyMD** - Material Design mobile interface
- **SQLite3** - Local database for data persistence
- **DateTime** - Accurate timestamping of all readings

## 🚀 Installation & Usage

### Prerequisites
```bash
pip install kivymd
```

Running the Application

```bash
python main.py
```

Daily Usage

1. Read your water meter - Note the current value
2. Open the app - Enter the meter value in the input field
3. View consumption - App instantly shows water used since last reading
4. Check history - Tap "SHOW HISTORY" to review all past readings

📊 How It Works

Automatic Consumption Calculation

```python
# Calculates water used since last reading
current_reading = 1500    # New meter value
previous_reading = 1480   # Last saved value
water_used = current_reading - previous_reading  # 20 liters
```

Data Persistence

· SQLite Database - Local file storage (water_usage.db)
· Timestamps - Automatic recording of reading date/time
· Historical Data - Complete audit trail of all consumption

🗃️ Database Architecture

Schema

```sql
CREATE TABLE usage(
    date TEXT,
    meter_value TEXT
)
```

Key Operations

· create_database() - Initializes database and table
· add_value(date, value) - Stores new meter readings
· get_data() - Retrieves latest reading for calculations
· get_history() - Fetches historical data (newest first)

🎨 Interface Features

· Large Consumption Display - Clear readout of water used
· Simple Input Field - Easy meter value entry with validation
· History Dialog - Scrollable list of all past readings
· Mobile-Optimized - Perfect for quick daily use on phones

🔧 Technical Implementation

Smart Validation

· Prevents duplicate entries for same meter value
· Handles first-time usage (no previous data)
· Validates numeric input format
· Graceful error messages for invalid inputs

Data Flow

1. Input Validation → Check for valid meter value
2. Usage Calculation → Compute difference from last reading
3. Data Storage → Save new reading with timestamp
4. UI Update → Display results to user

📁 Project Structure

```
water-usage-tracker/
├── main.py                    # Main KivyMD application
├── water_usage_database.py    # Database operations
├── requirements.txt           # Project dependencies
└── README.md                 # Project documentation
```

🌟 Practical Benefits

· Eliminates Manual Math - No more subtraction calculations
· Digital Record Keeping - Never lose track of meter readings
· Consumption Awareness - Track daily water usage patterns
· Complete Privacy - All data stored locally on your device
· Offline Functionality - No internet connection required

💡 Real-World Application

This app was created to solve the daily chore of:

· Manually recording water meter values
· Calculating consumption with pen and paper
· Maintaining physical records of usage history

🤝 Contributing

Potential enhancements could include:

· Consumption analytics and trend charts
· Usage alerts and notifications
· Multi-user support for families
· Data export functionality
· Consumption goals and savings tracking

From manual calculations to automated tracking - Making everyday water monitoring effortless and accurate! 💪