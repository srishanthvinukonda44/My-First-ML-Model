<div align="center">

# 🎓 Student Placement Predictor

**Enter a student's details and see whether the model predicts a placement.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Decision%20Tree-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white)

</div>

---

## ✨ About

My first machine learning project. I built the model in Google Colab and turned it into a website with Streamlit.
Website:https://my-first-ml-model-unsstbfqzyvhaqnahucbtt.streamlit.app/

## 📝 Inputs

| Input | Meaning |
|---|---|
| 📊 CGPA | Academic score out of 10 |
| 🛠️ Skills | Skill rating |
| 💻 Projects | Number of projects |
| 🏢 Internships | Number of internships |
| 📜 Certifications | Number of certificates |
| 🧩 DSA Score | Score out of 100 |

## ⚙️ How it works

`30 sample records` ➜ `24 for training, 6 for testing` ➜ `Decision Tree` ➜ `Placed or Not placed`

## 📈 Result

The model got **5 of 6 test students right (83%)**.

> **Note:** The trained tree uses only **Certifications** to decide. The dataset is very small, so this is a learning project and not for real decisions.

## 🚀 Run it on your computer

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📁 Files

| File | What it is |
|---|---|
| `app.py` | The website |
| `students.csv` | Sample data |
| `First_ML.ipynb` | My Colab notebook |
| `requirements.txt` | Libraries needed |

## 🔮 Next steps

- [ ] Use a larger, real dataset
- [ ] Compare other models
- [ ] Show how confident the prediction is
