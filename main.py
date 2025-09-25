import pandas as pd



from preprocessor import Preprocessor




df = pd.read_csv('train.csv')
preprocessor = Preprocessor(df)
