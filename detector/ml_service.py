
import joblib
import os
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, 'ml_models')

MODEL_FILES = {
    'Decision Tree': 'decision_tree.pkl',
    'Random Forest': 'random_forest.pkl',
    'KNN': 'knn.pkl',
    'SVM': 'svm.pkl'
}

loaded_models = {}

scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.pkl'))
feature_columns = joblib.load(
    os.path.join(MODEL_DIR, 'feature_columns.pkl')
)


def get_model(model_name):

    if model_name not in loaded_models:

        model_path = os.path.join(
            MODEL_DIR,
            MODEL_FILES[model_name]
        )

        loaded_models[model_name] = joblib.load(model_path)

    return loaded_models[model_name]


def analyze_dataset(file, model_name):

    columns = [
        'duration', 'protocol_type', 'service', 'flag',
        'src_bytes', 'dst_bytes', 'land', 'wrong_fragment',
        'urgent', 'hot', 'num_failed_logins', 'logged_in',
        'num_compromised', 'root_shell', 'su_attempted',
        'num_root', 'num_file_creations', 'num_shells',
        'num_access_files', 'num_outbound_cmds', 'is_host_login',
        'is_guest_login', 'count', 'srv_count',
        'serror_rate', 'srv_serror_rate', 'rerror_rate',
        'srv_rerror_rate', 'same_srv_rate', 'diff_srv_rate',
        'srv_diff_host_rate', 'dst_host_count',
        'dst_host_srv_count', 'dst_host_same_srv_rate',
        'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
        'dst_host_srv_diff_host_rate', 'dst_host_serror_rate',
        'dst_host_srv_serror_rate', 'dst_host_rerror_rate',
        'dst_host_srv_rerror_rate', 'label', 'difficulty'
    ]

    df = pd.read_csv(file, header=None, names=columns)

    actual_labels = (
        df['label'].str.lower() != 'normal'
    ).astype(int)

    df = df.drop(['label', 'difficulty'], axis=1)

    df = pd.get_dummies(df)

    df = df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    model = get_model(model_name)

    if model_name in ['KNN', 'SVM']:
        df = scaler.transform(df)

    predictions = model.predict(df)

    results = []

    for prediction in predictions:
        if prediction == 0:
            results.append('Normal')
        else:
            results.append('Attack')

    metrics = {
        'accuracy': round(
            accuracy_score(actual_labels, predictions) * 100, 2
        ),
        'precision': round(
            precision_score(actual_labels, predictions, zero_division=0) * 100, 2
        ),
        'recall': round(
            recall_score(actual_labels, predictions, zero_division=0) * 100, 2
        ),
        'f1_score': round(
            f1_score(actual_labels, predictions, zero_division=0) * 100, 2
        )
    }

    return results, metrics


def compare_all_models(file):

    columns = [
        'duration', 'protocol_type', 'service', 'flag',
        'src_bytes', 'dst_bytes', 'land', 'wrong_fragment',
        'urgent', 'hot', 'num_failed_logins', 'logged_in',
        'num_compromised', 'root_shell', 'su_attempted',
        'num_root', 'num_file_creations', 'num_shells',
        'num_access_files', 'num_outbound_cmds', 'is_host_login',
        'is_guest_login', 'count', 'srv_count',
        'serror_rate', 'srv_serror_rate', 'rerror_rate',
        'srv_rerror_rate', 'same_srv_rate', 'diff_srv_rate',
        'srv_diff_host_rate', 'dst_host_count',
        'dst_host_srv_count', 'dst_host_same_srv_rate',
        'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
        'dst_host_srv_diff_host_rate', 'dst_host_serror_rate',
        'dst_host_srv_serror_rate', 'dst_host_rerror_rate',
        'dst_host_srv_rerror_rate', 'label', 'difficulty'
    ]

    df = pd.read_csv(file, header=None, names=columns)

    # Representative sample of 3000 records
    df = df.sample(
        n=min(3000, len(df)),
        random_state=42
    )

    actual_labels = (
        df['label'].str.lower() != 'normal'
    ).astype(int)

    df = df.drop(['label', 'difficulty'], axis=1)

    df = pd.get_dummies(df)

    df = df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    results = {}

    for model_name in MODEL_FILES:

        model = get_model(model_name)

        model_data = df.copy()

        if model_name in ['KNN', 'SVM']:
            model_data = scaler.transform(model_data)

        predictions = model.predict(model_data)

        results[model_name] = round(
            accuracy_score(actual_labels, predictions) * 100, 2
        )

    return results
