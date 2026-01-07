# Luxury Fashion Price Prediction 

Machine learning project predicting luxury fashion product prices using ensemble methods.

**Course:** Introduction to Data Science and Advanced Programming  
**Institution:** University of Lausanne  
**Date:** January 2026

## Project Overview

This project develops and compares machine learning models to predict luxury fashion prices using real-world data from SSENSE, a luxury online retailer. The analysis demonstrates that ensemble methods (Random Forest) significantly outperform linear approaches in capturing the complex, non-linear pricing dynamics of luxury fashion markets.

### Key Results
- **Random Forest R²:** 0.569 (57% variance explained)
- **Mean Absolute Error:** $230 USD
- **Performance Gain:** 28.3% RMSE improvement over Linear Regression
- **Key Finding:** Brand accounts for 54.3% of predictive power

## Repository Structure

```
luxury-price-prediction/
├── luxury_price_prediction.ipynb    # Main analysis notebook
├── data/
│   └── ssense_products.csv          # Dataset (19,657 products)
├── results/
│   ├── model_comparison.png         # Performance comparison chart
│   └── feature_importance.png       # Feature importance visualization
├── test_models.py                   # Unit tests
├── requirements.txt                 # Python dependencies
├── luxury_report_final.pdf              # Full project report (SIAM format)
└── README.md                        # This file
```

## Quick Start

### Prerequisites
- Python 3.10+
- Jupyter Notebook

### Installation

```bash
# Clone the repository
git clone https://github.com/[jenniferjwn]/luxury-price-prediction.git
cd luxury-price-prediction

# Install dependencies
pip install -r requirements.txt

# Launch Jupyter Notebook
jupyter notebook luxury_price_prediction.ipynb
```

### Running the Analysis

Execute all cells in the notebook (Kernel → Restart & Run All). The analysis pipeline includes:
1. Data loading and cleaning
2. Feature engineering (18 features from 4 raw columns)
3. Train/test split (80/20)
4. Model training (Linear Regression + Random Forest)
5. Evaluation and visualization

Results are reproducible due to `random_state=42`.

## Dataset

**Source:** SSENSE luxury retailer (via Kaggle)  
**Size:** 19,919 products → 19,657 after cleaning  
**Features:**
- Brand (629 unique brands)
- Product description (text)
- Price (USD, $50-$20,000 range)
- Type (men's/women's)

**Engineered Features:**
- Categorical: brand encoding, gender
- Product types: bags, shoes, jackets, dresses, shirts, pants
- Materials: leather, cotton, silk, wool, denim
- Colors: black, white, blue, red
- Text: description length (complexity proxy)

## Methodology

### Algorithms Compared
1. **Linear Regression** (baseline)
   - Assumes linear feature-price relationships
   - RMSE: $609.73, R²: 0.161

2. **Random Forest** (ensemble method)
   - 100 trees, max depth 20
   - Captures non-linearities and interactions
   - RMSE: $437.02, R²: 0.569

### Evaluation Metrics
- **RMSE:** Root Mean Squared Error (penalizes large errors)
- **MAE:** Mean Absolute Error (interpretable in USD)
- **R²:** Coefficient of determination (variance explained)

## Key Findings

### Feature Importance (Random Forest)
| Feature | Importance | Insight |
|---------|------------|---------|
| Brand | 54.3% | Brand equity dominates pricing |
| Description Length | 16.1% | Complexity indicator |
| Jacket Category | 10.9% | Outerwear commands premium |
| Bag Category | 2.9% | Accessory segment |
| Color/Gender | <3% | Minimal impact |

### Business Implications
- Brand reputation is the primary price driver in luxury fashion
- Materials (leather, silk) have low importance, suggesting brand already signals quality
- Product category matters more than specific materials or colors
- Model achieves practical accuracy (MAE ≈ 40% of median price)

## Testing

Run unit tests to verify data integrity and feature engineering:

```bash
python -m pytest test_models.py -v
```

Tests include:
- Data loading validation
- No negative prices
- Feature extraction correctness
- Model training smoke tests

## Full Report

The complete analysis, methodology, and findings are available in `luxury_report_final.pdf` (10 pages, SIAM conference format).

## Future Work

**Data Enhancements:**
- Product images → CNN-based visual features
- Multi-retailer datasets for broader market coverage
- Temporal data for pricing trend analysis

**Modeling Improvements:**
- XGBoost/LightGBM for gradient boosting
- Advanced NLP (BERT embeddings for descriptions)
- Neural network architectures
- Cross-validation and hyperparameter optimization

**Applications:**
- Pricing error detection for retailers
- Market analysis and competitive intelligence
- Consumer price comparison tools

## References

1. Kapferer, J.-N., & Bastien, V. (2012). *The Luxury Strategy*. Kogan Page.
2. Breiman, L. (2001). Random Forests. *Machine Learning*, 45(1), 5-32.
3. Pedregosa, F., et al. (2011). Scikit-learn. *JMLR*, 12, 2825-2830.

## AI Tools Used

- **ChatGPT** (OpenAI): Debugging, implementation guidance
- **Claude** (Anthropic): Report structure, writing assistance

All AI assistance was for support only. Analysis, model training, and interpretation performed independently.

## Contact

**Author:** [Jennifer Shao]  
**Email:** [jennifer.shao@unil.ch]  
**Course:** UNIL - Introduction to Data Science and Advanced Programming

## License

This project is submitted as coursework for academic evaluation. Code and analysis available for educational purposes.

---

**Note:** To reproduce results exactly, use Python 3.10+ and install exact versions from `requirements.txt`.