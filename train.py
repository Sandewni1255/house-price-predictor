import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor  # <-- The new powerhouse!
from sklearn.metrics import mean_absolute_error, r2_score
import pickle

print("Loading King County housing dataset...")
df = pd.read_csv('kc_house_data.csv')
print(f"Dataset successfully loaded! Total houses: {df.shape[0]}")

# Using our exact same 10 structural features
features = ['bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 'floors', 'waterfront', 'view', 'condition', 'grade', 'yr_built']
X = df[features]
y = df['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training the Advanced Random Forest Engine (this might take a few seconds)...")
# n_estimators=100 means we are building 100 individual decision trees working together
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Calculating new model metrix")
predictions = model.predict(X_test)
r2 = r2_score(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)

print("\nUPGRADED MODEL PERFORMANCE ")
print(f" Accuracy Score (R²): {r2*100:.2f}%")
print(f" Average Prediction Error (MAE): ${mae:,.2f}")


with open('house_model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("\n Saved upgraded forest model over 'house_model.pkl'")