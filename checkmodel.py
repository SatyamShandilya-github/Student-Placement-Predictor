import pickle

model = pickle.load(
    open("placement_model.pkl", "rb")
)

print("Number of features:", model.n_features_in_)
