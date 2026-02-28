# Polish Lotto Analyzer 🎰

A Python-based web application that analyzes Polish lottery results and proposes numbers to play based on statistical analysis of previous draws.

## Features

- 📊 **Real-time Results**: Fetches the latest Polish Lotto results
- 🎯 **Smart Predictions**: AI-powered number suggestions based on:
  - Frequency analysis (most and least common numbers)
  - Statistical patterns from recent draws
  - Balancing hot and cold numbers
- 📈 **Detailed Analytics**: View frequency data and historical results
- 🎨 **Beautiful UI**: Modern, responsive web interface
- ⚡ **Fast & Efficient**: Built with Flask for quick response times

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd /home/miroslav/Projects/totto
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Activate the virtual environment** (if not already activated):
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Run the Flask app:**
   ```bash
   python app.py
   ```

3. **Open in your browser:**
   - Navigate to `http://localhost:5000`

## Web Scraping & Anti-Detection

The application includes advanced anti-bot detection evasion techniques:

### Implemented Techniques:
- **🔄 Rotating User-Agents** - Multiple browser identities (Chrome, Firefox, Safari on different OS)
- **🔐 Session Management** - Persistent cookies and connection state
- **📋 Realistic Headers** - Sec-Fetch-*, DNT, Pragma, Cache-Control headers
- **⏱️ Random Delays** - 0.5-2.0 second delays between requests to mimic human behavior
- **🔗 Referer Headers** - Requests appear from search engines or site navigation
- **🍪 Cookie Simulation** - Google Analytics cookies to look like returning visitor
- **✅ SSL/TLS Support** - Proper certificate handling

These techniques help bypass common anti-bot protections in web scrapers.

## Project Structure

```
totto/
├── app.py                  # Main Flask application
├── lotto_fetcher.py        # Fetches Polish Lotto results
├── lotto_analyzer.py       # Analyzes data and proposes numbers
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/
│   ├── index.html         # Main page
│   └── error.html         # Error page
└── static/                # Static files (CSS, JS, images)
```

## How It Works

### Data Fetching
The application attempts to fetch data from the official Polish Lotto API. If unavailable, sample data is used for demonstration.

### Number Prediction Algorithm
The analyzer uses multiple strategies:

1. **Frequency Analysis**: Numbers that appear more frequently in recent draws
2. **Due Numbers**: Numbers that haven't appeared recently (statistically due)
3. **Cold Numbers**: Numbers that rarely appear (for diversity)

The final prediction combines these strategies to propose 6 numbers to play.

### API Endpoints

- `GET /` - Main page with results and predictions
- `GET /api/refresh` - Refresh data and get latest results
- `GET /api/analysis` - Get detailed analysis data

## Dependencies

- **Flask** - Web framework
- **requests** - HTTP library for fetching data
- **beautifulsoup4** - HTML parsing (optional, for future scraping)
- **python-dateutil** - Date utilities

## Important Disclaimer ⚠️

**These predictions are based purely on statistical analysis. Lottery drawings are random events where each number has an equal probability of being drawn. This analysis does NOT guarantee winning numbers. Past performance does not predict future results.**

**Please play responsibly!**

## Future Enhancements

- [ ] Database to store historical results
- [ ] More advanced machine learning models
- [ ] Create custom prediction strategies
- [ ] Export results as PDF

## License

This project is provided as-is for educational purposes.

## Author

Created as a demonstration of Python web development with Flask and statistical analysis.
