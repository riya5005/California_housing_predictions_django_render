# predictions/ml_utils.py
import pickle
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))

regmodel = pickle.load(open(os.path.join(BASE, 'regmodel.pkl'), 'rb'))
scaler   = pickle.load(open(os.path.join(BASE, 'scaler.pkl'),   'rb'))

def predict_price(med_inc, house_age, ave_rooms, ave_bedrms,
                  population, ave_occup, latitude, longitude):

    data = np.array([[med_inc, house_age, ave_rooms, ave_bedrms,
                      population, ave_occup, latitude, longitude]])
    scaled = scaler.transform(data)
    output = regmodel.predict(scaled)[0]
    return round(float(output), 4)