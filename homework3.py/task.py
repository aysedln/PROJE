import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv('dava_sonuclari.csv')

# 2. Check for missing values
print("Missing values:\n", df.isnull().sum())

# 3. Separate features (X) and target (y)
X = df.drop('Outcome', axis=1)
y = df['Outcome']

# 4. Define preprocessing
categorical_features = ['Case Type']
numerical_features = ['Case Duration (Days)', 'Judge Experience (Years)', 
                     'Number of Witnesses', 'Legal Fees (USD)', 
                     "Plaintiff's Reputation", "Defendant's Wealth (USD)", 
                     'Number of Evidence Items', 'Number of Legal Precedents', 
                     'Settlement Offered (USD)', 'Severity']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_features),
        ('cat', OneHotEncoder(), categorical_features)
    ])

# 5. Apply preprocessing
X_processed = preprocessor.fit_transform(X)

# 6. Split data into train/test (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X_processed, y, test_size=0.2, random_state=42)

# 7. Train Decision Tree
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

# 8. Evaluate
y_pred = model.predict(X_test)
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1-Score:", f1_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 9. Visualize Decision Tree
plt.figure(figsize=(20, 10))
plot_tree(model, 
          feature_names=preprocessor.get_feature_names_out(),
          class_names=['Lose', 'Win'], 
          filled=True, 
          rounded=True)
plt.show()

# 10. Feature Importance
plt.figure(figsize=(10, 6))
plt.barh(preprocessor.get_feature_names_out(), model.feature_importances_)
plt.title("Feature Importance")
plt.show()