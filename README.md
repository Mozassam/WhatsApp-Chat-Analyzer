# WhatsApp Chat Analyzer

A data analytics project built using Python and Streamlit that analyzes WhatsApp chat exports and provides meaningful insights through interactive visualizations.

## Project Overview

WhatsApp Chat Analyzer helps users understand their messaging patterns by analyzing exported WhatsApp chat data. It provides statistics about messages, words, media, links, user activity, and frequently used emojis.

The application also generates word clouds and visualizes communication patterns to make chat analysis easier.

## Features

- **Total Statistics:** Calculate total messages, words, media shared, and URLs.
- **Most Active Users:** Identify the users who send the most messages.
- **Word Cloud:** Visualize the most frequently used words.
- **Emoji Analysis:** Identify and count frequently used emojis.
- **Timeline Analysis:** Analyze monthly and daily messaging activity.
- **Weekly Activity Map:** Identify the busiest days and months.
- **User-specific Analysis:** Analyze individual users or the entire group.
- **Most Common Words:** Identify frequently used words after removing stop words.

## Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- WordCloud
- URLExtract
- Emoji
- Regular Expressions

## Project Structure

```text
WhatsAppChatAnalyzer/
│
├── app.py
├── preprocessor.py
├── helper.py
├── stop_hinglish.txt
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/WhatsApp-Chat-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd WhatsApp-Chat-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How to Use

1. Export a WhatsApp chat without media in `.txt` format.
2. Open the WhatsApp Chat Analyzer application.
3. Upload the exported chat file.
4. Select a specific user or choose Overall.
5. Click **Show Analysis**.
6. Explore the statistics and visualizations.

## Project Objective

The objective of this project is to apply Python-based data analysis techniques to real-world chat data and extract meaningful insights through data processing and visualization.

## Author

**Mozassam Imam**

B.Tech Computer Science Engineering | Artificial Intelligence

GitHub: https://github.com/Mozassam

---
 If you find this project interesting, consider giving it a star!
