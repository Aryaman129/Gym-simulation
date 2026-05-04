import pandas as pd

def update_history(history, new_data):
    history.append(new_data["heart_rate"])
    return history

def create_dataframe(history):
    return pd.DataFrame(history, columns=["Heart Rate"])