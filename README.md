# 🩺 Medical QA Chatbot

A Medical Question Answering Chatbot built using **BioBERT, Transformers, and Streamlit** to answer healthcare-related queries from provided context.

## Features

* Medical domain question answering using BioBERT
* Modern Streamlit UI
* Confidence score visualization
* Context-based response generation
* Fast inference using transformer pipelines
* Interactive and responsive frontend

## Project Structure

```text
project/
│
├── medical_model/
│   ├── config.json
│   ├── model.safetensors
│   ├── tokenizer.json
│   └── tokenizer_config.json
│
├── app.py
├── medquad.csv
├── requirements.txt
└── README.md
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app.py
```

Application launches at:

```text
http://localhost:8501
```

## Usage

1. Enter a medical question
2. Provide medical context
3. Click **Generate Answer**
4. View answer and confidence score

## Example

**Question**

```text
What does glaucoma damage?
```

**Context**

```text
Glaucoma damages the optic nerve and may cause blindness.
```

## Tech Stack

* Python
* BioBERT
* Transformers
* Streamlit
* PyTorch

## Disclaimer

This application is for educational purposes only and should not replace professional medical advice.
