def train_regressor(x: np.ndarray, y: np.ndarray) -> sklearn.linear_model.Ridge: 
    best_regressor: sklearn.linear_model.Ridge
    min_mse = float('inf') 
    train_x, val_x, train_y, val_y = sklearn.model_selection.train_test_split(x, y, random_state=6, test_size=0.5)
    for alpha in np.arange(0, 10, 0.01):
        regressor = Ridge(alpha)
        regressor.fit(train_x, train_y)
        mse = mean_squared_error(val_y, regressor.predict(val_x))
        if mse < min_mse:
            min_mse = mse
            best_regressor = regressor
    return best_regressor