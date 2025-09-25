import pandas as pd
import numpy as np




class Preprocessor:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.num_features = [col for col in df.columns if df[col].dtype != 'object' and len(df[col].unique()) <= 25 ]
        self.kat_features = [col for col in df.columns  if col not in self.num_features]


    def mean_features(self):
        return self.df[self.num_features].mean()

    def delete_corr(self, threshold = 0.8):
        corr_matrix = self.df.corr().abs()
        corr_matrix_triu = corr_matrix.where(np.triu(np.ones(corr_matrix.shape)).astype(bool))

        corr_features = []
        for col in corr_matrix_triu:
            if any((corr_matrix_triu[col] > threshold ) & (corr_matrix_triu != 1)):
                corr_features.append(col)
        self.df = self.df.dfop(columns=corr_features)

    def fill_void(self):
        num_col = self.df.columns
        df_full = self.df.copy()
        for col in num_col:
            if self.df[col].isnull().any():
                df_full[col] = self.df[col].fillna(self.df[col].median())
                print(col,self.df[col].median())
        self.df = df_full

    def date_time(self):
        self.df['Create_dttm'] = pd.to_datetime(['create_dttm'])
        self.df['year'] = self.df['Create_dttm'].dt.year
        self.df['month'] = self.df['Create_dttm'].dt.month
        self.df['day'] = self.df['Create_dttm'].dt.day
        return self.df



