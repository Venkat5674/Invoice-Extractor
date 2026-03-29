# AI Invoice OCR System

This project is an end-to-end solution for extracting structured data from invoice images using Optical Character Recognition (OCR) and presenting the results in a user-friendly web interface. It consists of a Flask backend for OCR processing and a Streamlit frontend for user interaction.

## Features
- Upload invoice images (PNG, JPG, JPEG)
- Extracts raw text and structured fields (invoice number, date, GST, etc.)
- Displays extracted data as JSON and in a table
- Download results as Excel

## Project Structure
```
requirements.txt
backend/
    app.py           # Flask API for OCR
    ocr_engine.py    # OCR logic using PaddleOCR
    utils.py         # Invoice field extraction utilities
    uploads/         # Uploaded invoice images
frontend/
    app.py           # Streamlit web app
```

## Backend (Flask)
- **Endpoint:** `/ocr` (POST)
- Accepts an image file, saves it, runs OCR, and returns structured data as JSON.
- Uses [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) for text extraction.
- Extracts fields like invoice number, order number, dates, GST, PAN, addresses, state codes, place of supply/delivery, reverse charge, amount in words, and total amount.

## Frontend (Streamlit)
- Upload invoice images via web UI.
- Sends image to backend for OCR.
- Displays structured data as JSON and in a table.
- Allows downloading results as Excel.

## Setup Instructions

### 1. Install Dependencies
- Install Python 3.8+
- Install required packages (see `requirements.txt`)

```
pip install -r requirements.txt
```

- For PaddleOCR, you may need additional system dependencies. See [PaddleOCR installation guide](https://github.com/PaddlePaddle/PaddleOCR/blob/release/2.6/doc/doc_en/installation_en.md).


### 2. Run Backend

#### Option A: Using Conda (Recommended for PaddleOCR)
```
conda create -n invoice-ocr python=3.8
conda activate invoice-ocr
pip install -r requirements.txt
cd backend
python app.py
```

#### Option B: Using System Python
```
cd backend
python app.py
```

### 3. Run Frontend
```
cd ../frontend
streamlit run app.py
```

### 4. Usage
- Open the Streamlit app in your browser (usually at `http://localhost:8501`)
- Upload an invoice image and click "Extract Data"
- View and download the extracted data

## Requirements
- Python 3.8+
- Flask
- PaddleOCR
- Streamlit
- pandas
- requests
- openpyxl

## Notes
- The backend must be running before using the frontend.
- The backend listens on port 5000 by default.
- The frontend expects the backend at `http://127.0.0.1:5000/ocr`.

## License
MIT License
