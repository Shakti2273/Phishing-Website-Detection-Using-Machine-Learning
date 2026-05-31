# PhishGuard — Phishing Website Detection Using Machine Learning
**By Shakti Swarup Dash | Roll No. 2201292273**

---

## Project Structure

```
phishguard/
├── app.py                  # Flask web server
├── feature_extractor.py    # URL feature extraction (30+ features)
├── train_model.py          # Model training script
├── requirements.txt        # Python dependencies
├── model/
│   └── phishing_model.pkl  # Saved model (generated after training)
├── data/
│   └── phishing_dataset.csv  # Your dataset (optional)
└── templates/
    └── index.html          # Frontend UI
```

---

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Train the model

**Option A — Use your own dataset:**
Place a CSV file at `data/phishing_dataset.csv` with columns:
- `url` — the URL string
- `label` — 1 for phishing, 0 for legitimate

Then run:
```bash
python train_model.py
```

**Option B — Use the built-in demo model (no dataset needed):**
```bash
python train_model.py
```
If no dataset is found, a demo model is automatically trained on synthetic data.

### 3. Run the Flask server
```bash
python app.py
```

### 4. Open in browser
Visit: [http://localhost:5000](http://localhost:5000)

---

## API Endpoints

| Method | Endpoint    | Description                        |
|--------|-------------|------------------------------------|
| GET    | `/`         | Web UI                             |
| POST   | `/predict`  | Predict phishing for a URL         |
| POST   | `/features` | Extract features from a URL        |
| GET    | `/health`   | Server + model status              |

### Example API call
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"url": "http://paypal-secure-login.tk/verify"}'
```

### Example response
```json
{
  "url": "http://paypal-secure-login.tk/verify",
  "verdict": "Phishing",
  "label": "phishing",
  "risk_level": "High",
  "risk_score": 91.5,
  "confidence": 91.5,
  "features": { ... }
}
```

---

## Features Extracted (30+)

| Category     | Features                                                              |
|--------------|-----------------------------------------------------------------------|
| URL length   | url_length, url_length_flag                                           |
| Structure    | has_ip_address, has_at_symbol, has_double_slash, has_encoded_chars   |
| Domain       | has_dash_in_domain, subdomain_count, domain_length, suspicious_tld  |
| Protocol     | uses_https, uses_http                                                 |
| Characters   | dot_count, slash_count, question_count, equal_count, ampersand_count |
| Keywords     | keyword_count, has_phish_keyword                                      |
| Path/Query   | path_length, query_length, num_query_params                           |
| Ratio        | digit_ratio                                                           |

---

## Recommended Datasets

- [UCI Phishing Websites Dataset](https://archive.ics.uci.edu/ml/datasets/phishing+websites)
- [Kaggle Phishing URL Dataset](https://www.kaggle.com/datasets/taruntiwarihp/phishing-site-urls)
- [PhishTank](https://www.phishtank.com/developer_info.php)

---

## Model

- **Algorithm:** Random Forest Classifier (scikit-learn)
- **Train/Test split:** 80/20
- **Metrics reported:** Accuracy, Precision, Recall, F1, Confusion Matrix
