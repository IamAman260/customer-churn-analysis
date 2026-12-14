# Customer Churn Analysis

Telecom customer churn analysis using Python, Pandas and Matplotlib.

## Dataset
- Input file: `Telecom Customers Churn.csv` (provided for this project).
- The CSV itself does not include source/attribution metadata. Its structure resembles the commonly used IBM/Kaggle Telco Customer Churn dataset, but the original source has not been independently verified.
- `TotalCharges` has 11 blank values; these are converted to missing numeric values.

## Key results
- Total customers: **7,043**
- Churned customers: **1,869**
- Overall churn rate: **26.54%**

### Churn rate comparisons
| Contract       |   customers |   churned |   churn_rate |
|:---------------|------------:|----------:|-------------:|
| Month-to-month |        3875 |      1655 |        42.71 |
| One year       |        1473 |       166 |        11.27 |
| Two year       |        1695 |        48 |         2.83 |

**Tenure groups**
| TenureGroup   |   customers |   churned |   churn_rate |
|:--------------|------------:|----------:|-------------:|
| 0-12 months   |        2186 |      1037 |        47.44 |
| 13-24 months  |        1024 |       294 |        28.71 |
| 25-48 months  |        1594 |       325 |        20.39 |
| 49-72 months  |        2239 |       213 |         9.51 |

**Payment methods**
| PaymentMethod             |   customers |   churned |   churn_rate |
|:--------------------------|------------:|----------:|-------------:|
| Electronic check          |        2365 |      1071 |        45.29 |
| Mailed check              |        1612 |       308 |        19.11 |
| Bank transfer (automatic) |        1544 |       258 |        16.71 |
| Credit card (automatic)   |        1522 |       232 |        15.24 |

**Internet service**
| InternetService   |   customers |   churned |   churn_rate |
|:------------------|------------:|----------:|-------------:|
| Fiber optic       |        3096 |      1297 |        41.89 |
| DSL               |        2421 |       459 |        18.96 |
| No                |        1526 |       113 |         7.4  |

### Three strongest observed churn signals
1. **Short tenure:** 0–12 month customers have a **47.44%** churn rate; 49–72 month customers have **9.51%**.
2. **Month-to-month contracts:** churn is **42.71%**, compared with **2.83%** for two-year contracts.
3. **Electronic check:** churn is **45.29%**, compared with **15.24%** for automatic credit-card payments.

These are associations in the dataset, not proof of causation.

## Recommendations
1. Improve onboarding and service check-ins during the first year, especially the first 90 days. This targets the 0–12 month group’s 47.44% churn rate.
2. Offer clear, fairly priced longer-term plan options and explain their benefits. Month-to-month churn is 42.71% versus 2.83% for two-year plans.
3. Make automatic payment options easy to understand and activate. Electronic-check churn is 45.29% versus 15.24% for automatic credit cards. Test this intervention; the comparison does not prove payment method causes churn.

## Charts
Four charts are included in `charts/`: contract, tenure, payment method and internet service.

## Run the analysis
Keep `Telecom Customers Churn.csv` in the project root, then run:

```bash
pip install -r requirements.txt
python analysis.py
```

## Tools
Python, Pandas, Matplotlib.
