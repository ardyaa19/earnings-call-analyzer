# Earnings Call Intelligence Dashboard

An NLP-powered financial analysis platform that automatically analyzes corporate earnings call transcripts to extract sentiment, identify key discussion topics, and provide concise insights for investors and analysts.

## Overview

Public companies conduct quarterly earnings calls to discuss financial performance, future guidance, risks, and strategic initiatives with investors and analysts. These transcripts can span tens of pages and contain valuable signals regarding business performance and market outlook.

This project automates the analysis of earnings call transcripts using Financial NLP models to help users quickly understand:

* Overall management sentiment
* Major discussion topics
* Key business themes
* Important financial insights

---

## Features

### Financial Sentiment Analysis

Uses FinBERT, a BERT model trained specifically on financial text, to analyze sentiment across transcript chunks and generate an overall sentiment profile.

Example output:

* Positive Sentiment: 40%
* Neutral Sentiment: 60%
* Negative Sentiment: 0%

### Topic Extraction

Extracts the most important topics discussed during the earnings call using semantic keyword extraction.

Example topics:

* Artificial Intelligence
* Cloud Computing
* Data Center Growth
* Revenue Guidance
* Supply Chain Constraints

### Transcript Preprocessing

Implements a preprocessing pipeline to improve NLP quality by:

* Removing boilerplate conference-call text
* Removing operator statements
* Filtering repetitive company names
* Cleaning formatting inconsistencies
* Reducing noise in extracted topics

### Modular Pipeline Architecture

The project separates concerns into independent modules:

* `preprocessing.py`
* `sentiment.py`
* `topic_extractor.py`
* `summarizer.py`
* `app.py`

This design allows components to be upgraded independently without affecting the rest of the system.

---

## Project Architecture

```text
Raw Transcript
       |
       v
Preprocessing
       |
       +-------------------+
       |                   |
       v                   v
FinBERT              KeyBERT
Sentiment         Topic Extraction
       |                   |
       +---------+---------+
                 |
                 v
          Final Analysis
```

---

## Tech Stack

### NLP Models

* FinBERT
* KeyBERT
* Sentence Transformers

### Libraries

* Transformers
* PyTorch
* Pandas
* NumPy

### Development Tools

* Python
* Git
* GitHub
* Virtual Environments

### Planned Additions

* Streamlit dashboard
* Executive summary generation
* Risk detection module
* Management guidance extraction
* Deployment support

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd earnings-call-analyzer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Place an earnings call transcript inside the `data` directory:

```text
data/
└── transcript.txt
```

Run the application:

```bash
python app.py
```

Example output:

```text
Overall Sentiment

Positive Chunks : 40%
Neutral Chunks  : 60%
Negative Chunks : 0%

Key Topics

- Artificial Intelligence
- Cloud Computing
- Revenue Growth
- Data Centers
- Supply Chain
```

---

## Repository Structure

```text
earnings-call-analyzer/
│
├── data/
│
├── preprocessing.py
├── sentiment.py
├── topic_extractor.py
├── summarizer.py
├── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Future Improvements

* Dynamic company-name removal
* Speaker identification and filtering
* Earnings guidance detection
* Risk classification
* Executive summary generation
* Interactive Streamlit dashboard
* Model evaluation framework

---

## Motivation

Traditional earnings call analysis is time-consuming and requires manually reading long transcripts to identify important information.

This project explores how Financial NLP models can automate parts of this workflow and provide rapid insights into company performance and management outlook.

---

## License

This project is intended for educational and research purposes.
