
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


# ==========================================
# 1. HEAT WAVE MONITORING - Q15
# ==========================================

def heatwave_model():

    X = [
        [32, 65, 12],
        [35, 60, 10],
        [38, 50, 15],
        [40, 40, 8],
        [42, 35, 10],
        [45, 30, 6],
        [34, 70, 14],
        [43, 32, 7],
        [36, 55, 11],
        [41, 38, 9]
    ]

    y = [0, 0, 0, 1, 1, 1, 0, 1, 0, 1]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nHeat Wave Model Accuracy:", accuracy)

    return accuracy


# ==========================================
# 2. SUGARCANE IRRIGATION - Q16
# ==========================================

def irrigation_model():

    X = [
        [20, 35, 40],
        [35, 30, 60],
        [15, 38, 35],
        [40, 28, 65],
        [25, 34, 45],
        [45, 29, 70],
        [18, 37, 38],
        [50, 27, 75],
        [22, 36, 42],
        [42, 31, 68]
    ]

    y = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nIrrigation Model Accuracy:", accuracy)

    return accuracy


# ==========================================
# 3. THERMAL BATTERY MONITORING - Q17
# ==========================================

def battery_model():

    X = [
        [35, 12.5],
        [38, 12.3],
        [40, 12.1],
        [42, 11.9],
        [45, 11.5],
        [55, 10.5],
        [60, 10.2],
        [65, 9.8],
        [50, 10.8],
        [37, 12.4]
    ]

    y = [
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 0
    ]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nBattery Model Accuracy:", accuracy)

    return accuracy


def run_all_models():

    print("MONITORING ML APPLICATION")
    print("=========================")

    results = {
        "Heatwave": heatwave_model(),
        "Irrigation": irrigation_model(),
        "Battery": battery_model()
    }

    print("\nFinal Model Evaluation:")

    for name, accuracy in results.items():
        print(name, "Accuracy:", round(accuracy, 2))

    return results


if __name__ == "__main__":
    run_all_models()
