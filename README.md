# Spam SMS Detector

A machine-learning application that classifies a text SMS message as **SPAM** or **HAM (NOT SPAM)** and displays the prediction probability.

The project uses **TF-IDF** to convert message text into numerical features and a trained **Logistic Regression** classifier to make predictions. It includes a Streamlit web interface, a Tkinter desktop interface, and Jupyter notebooks for training and testing.

## Features

- Classifies SMS messages as Spam or Ham.
- Displays the predicted class probability.
- Provides a Streamlit web interface.
- Provides a Tkinter desktop interface.
- Includes notebooks for model training/evaluation and interactive prediction.
- Uses saved model and vectorizer files so the applications do not need to train the model each time.

## Model and Dataset

The project report describes a labelled dataset of **5,574 SMS messages**:
- **4,827 Ham** messages (86.6%)
- **747 Spam** messages (13.4%)

The reported evaluation on a held-out test set of 1,115 messages is:
- Accuracy: **97.94%**
- Spam precision: **89.9%**
- Spam recall: **95.3%**
- Spam F1-score: **92.5%**

These are the results reported in the project report; results can differ if the model is retrained with different data or settings.

## Project Files

| File | Description |
|---|---|
| `web_app.py` | Streamlit web application |
| `tkinter_app_source_code.py` | Tkinter desktop application |
| `source_code.ipynb` | Data loading, preprocessing, model training, evaluation and model saving notebook |
| `run_model.ipynb` | Notebook for entering an SMS and predicting its class |
| `data.csv` | Labelled SMS dataset used for training |
| `spam_sms_detector.pkl` | Saved Logistic Regression model |
| `tfidf.pkl` | Saved TF-IDF vectorizer |
| `Spam_SMS_Detector_Report(1).pdf` | Project report |

> Keep `spam_sms_detector.pkl` and `tfidf.pkl` in the working directory when running either application. The Tkinter source also references an `sms.ico` icon file; that file must be supplied alongside the application or the icon-loading line should be adjusted/removed.

## Requirements

- Python 3.x
- `scikit-learn`
- `joblib`
- `streamlit` (for the web app)
- Jupyter Notebook (optional, for running notebooks)
- Tkinter (usually included with standard Python installations)

Install the Python packages:

```bash
python -m pip install scikit-learn joblib streamlit notebook
```

For training or running the training notebook, install the data/science dependencies too:

```bash
python -m pip install pandas numpy matplotlib
```

## Run the Web Application

1. Place `web_app.py`, `spam_sms_detector.pkl`, and `tfidf.pkl` in the same directory.
2. Open a terminal in that directory.
3. Install the requirements.
4. Start Streamlit:

```bash
streamlit run web_app.py
```

5. Open the local URL printed by Streamlit in your browser.
6. Enter an SMS message and click **Submit**.

## Run the Desktop Application

1. Place `tkinter_app_source_code.py`, `spam_sms_detector.pkl`, and `tfidf.pkl` in the same directory.
2. Ensure the `sms.ico` file referenced by the source is present, or remove/change the `iconbitmap` line.
3. Run:

```bash
python tkinter_app_source_code.py
```

4. Enter an SMS message and click **Submit**.

## Train the Model

1. Keep `data.csv` in the notebook's working directory.
2. Install the training dependencies.
3. Open `source_code.ipynb` in Jupyter Notebook.
4. Run the cells in order. The notebook splits the data into training and test sets, applies TF-IDF vectorization, trains Logistic Regression, evaluates the model, and saves:
   - `spam_sms_detector.pkl`
   - `tfidf.pkl`

The notebook uses an 80/20 train-test split, `random_state=42`, stratified sampling, TF-IDF with unigrams and bigrams, and Logistic Regression with `class_weight="balanced"`.

## Make a Prediction in a Notebook

Open `run_model.ipynb`, ensure the two `.pkl` files are in its working directory, and run the cell. Enter the SMS message when prompted.

## How It Works

```text
SMS message
    |
    v
TF-IDF vectorizer
    |
    v
Logistic Regression model
    |
    v
Predicted class + probability
    |
    +----> SPAM
    |
    +----> HAM (NOT SPAM)
```

## Limitations

- The project report describes a model trained and evaluated on English-language SMS text.
- It classifies text only; it does not analyse images, audio or video.
- A probability score is a model estimate, not a guarantee that a message is safe or malicious.
- The Streamlit and Tkinter applications load local `.pkl` files. Only load model files from trusted sources.
- The current web app and desktop app require the model and vectorizer files at runtime.

## Future Improvements

Possible extensions identified in the project report include multilingual support, model retraining on newer spam examples, a REST API, improved user feedback, and real-time on-device SMS filtering.

## Author

**Hemant Pandey**  
GitHub: [hemantp121](https://github.com/hemantp121)

## Disclaimer

This project is intended for educational and demonstration purposes. Do not rely on its predictions as the sole basis for security decisions.
