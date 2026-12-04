# ML Projects
pip install -r requirements.txt   (optional: pip install shap)

| Project | Command | Dataset |
|---|---|---|
| Sentiment | `python 1_sentiment_analysis.py --data IMDB_Dataset.csv` then `streamlit run 1b_sentiment_app.py` | IMDB 50K (Kaggle) |
| Fraud | `python 2_credit_card_fraud.py --data creditcard.csv` | ULB Credit Card Fraud (Kaggle) |
| Fake news | `python 3_fake_news_detection.py --fake Fake.csv --true True.csv` | ISOT (Kaggle) |
| House price | `python 4_house_price_prediction.py --data train.csv --target SalePrice` | Ames House Prices (Kaggle) |
