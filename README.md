# Raptive Data Science Assignment

**Candidate**: Febin  
**Position**: Data Scientist  
**Date**: October 2025

---

## 📋 Overview

This repository contains my submission for the Raptive Data Science assignment, which consists of two parts:

1. **Statistical Analysis**: Examining the relationship between time on page and revenue
2. **Streamlit Application**: Interactive demonstration of the Central Limit Theorem

---

## 📊 Part 1: Time on Page vs Revenue Analysis

### Key Findings

The analysis reveals a **remarkable discovery**: the relationship between time on page and revenue **completely reverses** when controlling for other variables.

- **Unadjusted Correlation**: -0.555 (negative relationship)
- **Adjusted Correlation**: +0.429 (positive relationship)
- **Change**: 177% direction reversal
- **Conclusion**: The relationship **DOES** change significantly when controlling for browser, platform, and site

### Files

- `Raptive_Data_Analysis_Febin.pdf` - Main report (non-technical and technical audiences)
- `Code_Appendix_Febin.html` - Complete code documentation
- `analysis.py` - Python script for statistical analysis

### Methodology

1. **Simple Correlation Analysis**: Pearson correlation between time on page and revenue
2. **Linear Regression**: Basic relationship modeling
3. **Multiple Regression**: Controlling for browser, platform, and site
4. **Partial Correlation**: Isolating the true effect of time on page
5. **Subgroup Analysis**: Examining relationships within different categories

### Statistical Techniques Used

- Pearson correlation coefficient
- Simple linear regression
- Multiple linear regression
- Partial correlation (residuals method)
- Hypothesis testing (p-values, significance tests)
- Data visualization (scatter plots, density plots, residual plots)

### Key Insight: Simpson's Paradox

This analysis demonstrates a classic case of **Simpson's Paradox**, where:
- The overall trend shows a negative relationship
- Within each subgroup, the relationship is also negative
- But when properly controlling for confounders, the true effect is **positive**

This happens because browser, platform, and site are **confounding variables** that are associated with both time on page and revenue in complex ways.

---

## 🎯 Part 2: Central Limit Theorem Interactive Demo

### Live Demo

🚀 **[Launch Streamlit App](https://share.streamlit.io/your-username/raptive-assignment/main/streamlit_app.py)**

### What It Demonstrates

The application provides an interactive visualization of the **Central Limit Theorem** (CLT), one of the most fundamental concepts in statistics.

**Core Concept**: When you repeatedly sample from ANY distribution and calculate sample means, those means will follow a normal distribution, regardless of the original distribution's shape.

### Features

- **4 Different Source Distributions**:
  - Exponential (highly skewed)
  - Uniform (flat)
  - Beta (bimodal)
  - Chi-Square (right-skewed)

- **Interactive Controls**:
  - Adjust sample size (n)
  - Change number of samples
  - See real-time updates

- **Statistical Validation**:
  - Shapiro-Wilk normality test
  - Q-Q plots
  - Standard error comparisons
  - Skewness and kurtosis metrics

### Why This Matters

The CLT is the foundation of:
- Hypothesis testing
- Confidence intervals
- A/B testing
- Quality control
- Survey sampling
- Most inferential statistics

### Running Locally

```bash
# Clone the repository
git clone https://github.com/your-username/raptive-assignment.git
cd raptive-assignment

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py
```

---

## 🛠️ Technical Stack

### Data Analysis
- **Python 3.9+**
- **pandas** - Data manipulation
- **numpy** - Numerical computations
- **scipy** - Statistical tests
- **scikit-learn** - Machine learning models
- **matplotlib/seaborn** - Visualization

### Streamlit App
- **Streamlit** - Web framework
- **scipy.stats** - Statistical distributions
- **matplotlib** - Plotting

---

## 📁 Repository Structure

```
raptive-assignment/
│
├── README.md                           # This file
├── requirements.txt                     # Python dependencies
│
├── data/
│   └── testdata__1_.csv                # Original dataset
│
├── analysis/
│   ├── analysis.py                     # Main analysis script
│   ├── Raptive_Data_Analysis_Febin.pdf # Final report
│   └── Code_Appendix_Febin.html        # Code documentation
│
├── streamlit_app.py                    # Streamlit application
│
└── visualizations/
    ├── main_analysis.png               # Key visualizations
    └── analysis_visualizations.png     # Detailed plots
```

---

## 🎓 Key Takeaways

### From Part 1 (Data Analysis)

1. **Always control for confounders** - The unadjusted relationship can be misleading
2. **Simpson's Paradox is real** - Aggregate trends can reverse when properly analyzed
3. **Context matters** - Browser, platform, and site significantly impact the revenue relationship
4. **Multiple perspectives** - Use various statistical techniques to validate findings

### From Part 2 (CLT Demo)

1. **Normality emerges from chaos** - Any distribution → normal distribution of means
2. **Sample size matters** - Larger n = more normal distribution
3. **Practical applications** - Foundation for most statistical inference
4. **Visual validation** - Q-Q plots and histograms confirm theoretical predictions

---

## 🔗 Connect

**Febin**  
Data Scientist Candidate | Raptive

*"The goal is to turn data into information, and information into insight."* - Carly Fiorina

---

## 📝 License

This project is submitted as part of a job application and is intended for evaluation purposes only.

---

## 🙏 Acknowledgments

Thank you to Charlie Egan and Patrick McCann at Raptive for the opportunity to work on this interesting assignment. The data analysis problem perfectly demonstrates the importance of proper statistical control, and the Streamlit component showcases one of my favorite statistical concepts!

