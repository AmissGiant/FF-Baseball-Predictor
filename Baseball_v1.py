import pandas as pd
import numpy as np
import matplotlib as mpl

class BaseballDataProcessor:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = None

    def load_data(self):
        