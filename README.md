\# 💧 AquaCheck AI – Water Potability Prediction System



\### Intelligent Water Quality Analysis Using Machine Learning



AquaCheck AI is an interactive machine-learning web application designed to analyse water quality parameters and predict whether a water sample belongs to the potable or non-potable category.



The application uses a trained Support Vector Machine (SVM) model and provides a user-friendly dashboard built with Streamlit.



\## 🌊 Project Overview



Access to clean drinking water is essential for public health. Water quality depends on several physical and chemical characteristics.



AquaCheck AI explores how machine learning can use these characteristics to classify water samples.



Users can enter water quality measurements through the web interface and receive an instant model-generated classification.



\## ✨ Key Features



\- Interactive and colourful web dashboard

\- Water quality analysis using nine input parameters

\- Machine learning-based potability prediction

\- Data preprocessing and missing-value handling

\- Exploratory Data Analysis with visualisations

\- Comparison of four machine learning algorithms

\- Confusion matrix and ROC curve evaluation

\- Saved and reusable SVM model



\## 🧪 Input Parameters



The application uses the following nine features:



1\. pH

2\. Hardness

3\. Solids

4\. Chloramines

5\. Sulfate

6\. Conductivity

7\. Organic Carbon

8\. Trihalomethanes

9\. Turbidity



\## 🤖 Machine Learning Algorithms



Four algorithms were trained and evaluated:



\- Logistic Regression

\- Decision Tree

\- Random Forest

\- Support Vector Machine (SVM)



The SVM model was selected based on its F1-score for the potable class.



\## 📊 Model Performance



| Evaluation Metric | SVM Result |

|---|---:|

| Accuracy | 62.20% |

| Precision | 51.59% |

| Recall | 50.78% |

| F1-Score | 51.18% |

| ROC-AUC | 0.644 |



These results are from the project's 20% held-out test set.



\## 🛠️ Technologies Used



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Scikit-learn

\- Streamlit

\- Joblib

\- Git and GitHub



\## 📁 Project Structure



```text

Water-Potability-Test/

│

├── app.py

├── data\_analysis.py

├── data\_preprocessing.py

├── eda.py

├── model\_training.py

├── model\_evaluation.py

│

├── data/

│   └── water\_potability.csv

│

├── models/

│   └── best\_water\_potability\_model.pkl

│

├── outputs/

│   ├── cleaned\_water\_potability.csv

│   ├── model\_comparison.csv

│   ├── eda/

│   └── evaluation/

│

├── README.md

└── requirements.txt

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR-USERNAME/Water-Potability-Test.git

cd Water-Potability-Test

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the environment on Windows



```cmd

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Run the application



```bash

streamlit run app.py

```



The application will open in your browser.



\## 🔬 Project Workflow



1\. Dataset collection

2\. Data exploration and analysis

3\. Missing-value identification

4\. Data preprocessing

5\. Exploratory Data Analysis

6\. Model training and comparison

7\. Model evaluation

8\. Best model selection

9\. Interactive web application development



\## 🚀 Future Enhancements



\- Improve model performance through hyperparameter tuning.

\- Explore additional machine learning algorithms.

\- Add interactive data visualisation dashboards.

\- Integrate real-time water-quality sensor data.

\- Deploy the application to a cloud platform.

\- Explore explainable AI techniques for prediction transparency.



\## ⚠️ Disclaimer



AquaCheck AI is an educational machine-learning project. Its predictions are not a substitute for certified laboratory water testing or regulatory drinking-water standards. A model prediction of "potable" does not guarantee that a water sample is safe to drink.



\## 👨‍💻 Project Information



\*\*Project:\*\* Water Potability Prediction System  

\*\*Developer:\*\* Singam Shivaji  

\*\*College:\*\* TKR College of Engineering and Technology  

\*\*Technology:\*\* Machine Learning and Streamlit  

\*\*Project Category:\*\* VOIS Machine Learning Project



\---



\### 💧 AquaCheck AI

\*Exploring cleaner water through the power of Artificial Intelligence.\*

