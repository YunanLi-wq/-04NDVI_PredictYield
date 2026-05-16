import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv1D, MaxPooling1D, Flatten, Dense, Dropout
from filefilder import finder
import warnings
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv1D, MaxPooling1D, Flatten, Dense, Dropout, BatchNormalization, Activation
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau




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
X = df.drop('Yield', axis=1)  # Input features
y = df['Yield']  # Output target

# Scale the features
scaler_X = MinMaxScaler(feature_range=(0, 1))
scaler_y = MinMaxScaler(feature_range=(0, 1))

X_scaled = scaler_X.fit_transform(X)
y_scaled = scaler_y.fit_transform(y.values.reshape(-1, 1))

# Convert to sequences for CNN
def create_sequences(X, y, sequence_length=5):
    X_seq, y_seq = [], []
    for i in range(len(X) - sequence_length):
        X_seq.append(X[i: i + sequence_length])
        y_seq.append(y[i + sequence_length])
    return np.array(X_seq), np.array(y_seq)

sequence_length = 5  # Number of time steps in sequences
X_seq, y_seq = create_sequences(X_scaled, y_scaled, sequence_length)

# Splitting the data
X_train, X_test, y_train, y_test = train_test_split(X_seq, y_seq, test_size=0.2, random_state=42)


# Model initialization
model = Sequential([
    Conv1D(filters=64, kernel_size=1, input_shape=(X_train.shape[1], X_train.shape[2])),
    BatchNormalization(),
    Activation('relu'),
    MaxPooling1D(pool_size=2),
    Conv1D(filters=64, kernel_size=1),
    BatchNormalization(),
    Activation('relu'),
    MaxPooling1D(pool_size=2),
    Flatten(),
    Dense(100, activation='relu'),
    Dropout(0.5),
    Dense(1)
])

# Compile the model
model.compile(optimizer='adam', loss='mean_squared_error')
model.summary()


early_stopping = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
reduce_lr = ReduceLROnPlateau(monitor='val_loss', factor=0.2, patience=5, min_lr=0.001)

history = model.fit(X_train, y_train, epochs=100, batch_size=32, validation_data=(X_test, y_test),
                    callbacks=[early_stopping, reduce_lr], verbose=2)
# Fit the model


# Evaluate the model
def evaluate_model(model, X, y, scaler_y):
    pred = model.predict(X)
    pred_inverse = scaler_y.inverse_transform(pred)
    y_inverse = scaler_y.inverse_transform(y)
    rmse = np.sqrt(mean_squared_error(y_inverse, pred_inverse))
    r2 = r2_score(y_inverse, pred_inverse)
    return rmse, r2

train_rmse, train_r2 = evaluate_model(model, X_train, y_train, scaler_y)
test_rmse, test_r2 = evaluate_model(model, X_test, y_test, scaler_y)

print(f"Training RMSE: {train_rmse:.3f}, R2: {train_r2:.3f}")
print(f"Testing RMSE: {test_rmse:.3f}, R2: {test_r2:.3f}")
