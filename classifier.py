from sklearn.naive_bayes import GaussianNB

X = []
y = []

model = GaussianNB()

def train():
    global X, y
    X = [
        [1,1,1,120], [0,0,0,40], [1,1,0,90], [0,0,0,20]
    ]
    y = [1,0,1,0]  # 1 = phishing, 0 = safe
    model.fit(X, y)

def predict(features):
    vector = [[
        int(features["has_link"]),
        int(features["urgent_words"]),
        int(features["money_terms"]),
        features["length"]
    ]]
    return model.predict(vector)[0]
