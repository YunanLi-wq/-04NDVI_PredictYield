import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv1D, MaxPooling1D, Flatten, Dense, Dropout, Reshape, Bidirectional
from filefilder import finder
import warnings
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Conv1D, MaxPooling1D, Dense, Flatten, Dropout, TimeDistributed, BatchNormalization, RepeatVector
from sklearn.metrics import mean_squared_error, r2_score
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.decomposition import PCA




# Example usage within a script:
# train_rmse, train_r2 = evaluate_model(model, X_train, y_train, scaler_y)
# test_rmse, test_r2 = evaluate_model(model, X_test, y_test, scaler_y)

from sklearn.metrics import r2_score
warnings.filterwarnings("ignore")

resultdir =  './NNresult/'
finder().makedir(resultdir)

summary = pd.read_csv('Have_Yield_Drilling.csv', index_col=0)
corrtable = pd.read_csv('CorrelativeSentinel.csv', index_col=0)
corrtable2 = pd.read_csv('CorrelationWeather.csv', index_col=0)

for sentinelThreshold in range(1, 0, -1):
    HighReColumns = corrtable[corrtable['Yield'].abs() >= (sentinelThreshold / 10)]['index'].tolist()
    for weatherThreshold in range(1, 0, -1):
        HighReColumns2 = corrtable2[corrtable2['Yield'].abs() >= (weatherThreshold / 10)]['index'].tolist()

        HighReColumns = HighReColumns + HighReColumns2
        for i in range(1, 2):
            summary1 = summary[~summary['SoilType'].isna()]
            # summary1 = summary1[summary1['Yield']<20]
            df = summary1[HighReColumns + ['Yield']]
            ############# +['SoilType', 'Height', 'HeightDifference']
            # print(HighReColumns)
            df = df.dropna().reset_index(drop=True)

print(len(df))

# Assuming 'df' is your DataFrame and has been loaded properly
# Select features and target
X = df.drop('Yield', axis=1).values
y = df['Yield'].values

# Normalize features
scaler_X = MinMaxScaler()
X_scaled = scaler_X.fit_transform(X)
# pca = PCA(n_components=0.95)
# X_scaled = pca.fit_transform(X_scaled)
# Normalize target
y = y.reshape(-1, 1)
scaler_y = MinMaxScaler()
y_scaled = scaler_y.fit_transform(y)

pca = PCA(n_components=0.95)  # Adjust the number of components as needed
X_pca = pca.fit_transform(X_scaled)

X_pca = X_pca.reshape(X_pca.shape[0], 1, X_pca.shape[1])

# Normalize target
y = y.reshape(-1, 1)
scaler_y = MinMaxScaler()
y_scaled = scaler_y.fit_transform(y)

# Splitting the data
X_train, X_test, y_train, y_test = train_test_split(X_pca, y_scaled, test_size=0.2, random_state=42)

# Define the LSTM-CNN model (updated input_shape based on PCA output)
model = Sequential([
    Conv1D(filters=32, kernel_size=1, activation='relu', padding='same', input_shape=(1, X_train.shape[2])),
    Reshape((1, 32)),
    LSTM(50, return_sequences=True),
    Dropout(0.2),
    LSTM(50),
    Dropout(0.2),
    Dense(50, activation='relu'),
    Dense(1)
])

model.compile(optimizer=Adam(learning_rate=0.001), loss='mean_squared_error')

# Callbacks
early_stopping = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.1, patience=5, min_lr=0.0001)

# Train the model
history = model.fit(
    X_train, y_train,
    epochs=50,
    batch_size=32,
    validation_data=(X_test, y_test),
    callbacks=[early_stopping, reduce_lr],
    verbose=1
)

# Evaluation function remains the same
def evaluate_model(model, X, y, scaler_y):
    pred = model.predict(X)
    pred_inverse = scaler_y.inverse_transform(pred)
    y_inverse = scaler_y.inverse_transform(y)
    rmse = np.sqrt(mean_squared_error(y_inverse, pred_inverse))
    r2 = r2_score(y_inverse, pred_inverse)
    return rmse, r2

# Evaluate the model
train_rmse, train_r2 = evaluate_model(model, X_train, y_train, scaler_y)
test_rmse, test_r2 = evaluate_model(model, X_test, y_test, scaler_y)

print(f"Training RMSE: {train_rmse:.3f}, R2: {train_r2:.3f}")
print(f"Testing RMSE: {test_rmse:.3f}, R2: {test_r2:.3f}")