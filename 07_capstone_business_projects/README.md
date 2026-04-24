# 🏆 Module 7 — Capstone Business Projects

> End-to-end machine learning applied to real-world competitive gaming data — demonstrating full pipeline thinking from raw data through model deployment decisions.

---

## 📓 Notebooks

| Notebook | Domain | Objective |
|----------|--------|-----------|
| `m07_n01_final_project_league_of_legends_match_predictor.ipynb` | Competitive Gaming / Sports Analytics | Predict match outcomes from in-game statistics using classical ML + DL |

---

## 🧠 Project Breakdown: League of Legends Match Predictor

### Business Problem
> **Can we predict which team wins a League of Legends match using mid-game statistics?**
> This mirrors real-world sports analytics and strategic decision-support systems.

### Pipeline Stages

```
📊 Raw Match Data
       ↓
🔍 EDA & Feature Analysis
       ↓
⚙️  Feature Engineering (gold diff, KDA, objective control)
       ↓
🏗️  Model Training (Logistic Regression, Random Forest, Gradient Boosting, NN)
       ↓
📈 Evaluation (Accuracy, ROC-AUC, Feature Importance)
       ↓
🎯 Insights & Deployment Decisions
```

### Key Features Engineered
| Feature | Description |
|---------|-------------|
| Gold difference | Proxy for economic advantage at N minutes |
| KDA ratio | Kill-Death-Assist — individual & team performance |
| Objective control | Dragon/Baron/Tower priority scores |
| Early game pressure | First blood, first tower indicators |
| Vision score delta | Map information asymmetry |

### Models Compared
- **Logistic Regression** — baseline, interpretable coefficients
- **Random Forest** — ensemble, non-linear patterns
- **Gradient Boosting (XGBoost/LightGBM)** — high-performance structured data
- **Neural Network** — tabular MLP, batch normalization

### Evaluation Metrics
- Accuracy, Precision, Recall, F1-Score
- ROC-AUC curve
- Feature importance analysis (permutation + SHAP-style)

---

## 💡 Skills Demonstrated

- **Domain expertise translation** — converting game mechanics into ML features
- **Feature engineering creativity** — derived metrics from raw event data
- **Model selection & comparison** — systematic benchmark across algorithm families
- **Business framing** — presenting predictions as decision-support tools
- **Reproducibility** — fixed random seeds, documented preprocessing steps

---

## 📊 Results Summary

> *Full results available in the notebook — key finding: gold difference at 15 minutes is the single most predictive feature, outperforming KDA and objective control in isolation.*

---

## 🔗 Related Modules

- [Deep Learning — CNN & NN](../02_deep_learning_cnn_nn/) — NN architecture used in tabular classification
- [NLP, RAG & Embeddings](../05_nlp_rag_embeddings/) — language-based feature extraction as extension

---

## 🚀 Extending This Project

Potential next steps for portfolio depth:
1. **API deployment** — wrap the best model as a FastAPI endpoint
2. **Real-time prediction** — stream live match data via Riot Games API
3. **Time-series modelling** — predict outcome probability *over time* during a match
4. **SHAP explanations** — add model interpretability layer
