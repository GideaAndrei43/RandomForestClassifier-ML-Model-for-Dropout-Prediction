
---

## 📝 Descrierea datelor

- **Features (exemple):**
  - `Age` – vârsta studentului
  - `CGPA` – media generală
  - `Family_Income` – venit familial (log-transformat pentru skewness)
  - `Semester`, `Anul`, `Facultatea` – date categorice
  - `Gender` – binar (`Male`/`Female`)
- **Target:** `Dropout` (0 = nu abandonează, 1 = abandonează)

---

## ⚙️ Preprocesare

- Valorile lipsă imputate:
  - Numeric → medie sau mediană în funcție de skewness
  - Categorical → cea mai frecventă valoare (mode)
- String-uri convertite în numeric:
  - Binare (True/False, Male/Female) → 0/1
  - Categorice multiple → One-Hot Encoding
- Log-transform aplicat pentru `Family_Income` pentru reducerea skewness

---

## 🧠 Model

- **Tip:** Random Forest Classifier
- **Scor:** ~0.799 accuracy pe setul de test
- Se poate extinde cu:
  - Ajustarea parametrilor (`n_estimators`, `max_depth`)
  - Cross-validation
  - Echilibrare clase (`class_weight='balanced'`)

---

## 📈 Evaluare

Metrici recomandate pentru clasificare binară:

- Accuracy
- Confusion Matrix
- Precision, Recall, F1-score (mai ales pentru clasa Dropout)

---

## 💻 Cum să rulezi proiectul

1. Clonează repository:

```bash
git clone https://github.com/username/LearningPy.git
cd LearningPy
