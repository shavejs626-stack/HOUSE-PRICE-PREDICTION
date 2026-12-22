def add_features(X):
    X = X.copy()
    X["HouseAge"] = X["YrSold"] - X["YearBuilt"]
    X["TotalBath"] = X["FullBath"] + X["BsmtFullBath"] + 0.5 * (X["HalfBath"] + X["BsmtHalfBath"])
    X["TotalSF"] = X["GrLivArea"] + X["TotalBsmtSF"]
    return X
