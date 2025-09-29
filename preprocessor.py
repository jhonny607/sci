import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os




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

    def plot_numeric_distributions(self, output_path='numeric_distributions.png'):
        numeric_cols = self.df.select_dtypes(include=[int, float]).columns
        num_cols = len(numeric_cols)
        nrows = (num_cols // 3) + (1 if num_cols % 3 != 0 else 0)
        fig, axes = plt.subplots(nrows=nrows, ncols=3, figsize=(16, nrows * 5))
        axes = axes.flatten()
        for ax, col in zip(axes, numeric_cols):
            sns.histplot(data=self.df, x=col, hue='Region', ax=ax, alpha=0.7, kde=True)
            ax.set_title(f'{col}')
            ax.set_xlabel(col)
            ax.set_ylabel('Frequency')
            ax.tick_params(axis='x', labelrotation=45)
            ax.grid()
        for i in range(len(numeric_cols), len(axes)):
            fig.delaxes(axes[i])
        plt.tight_layout()
        plt.savefig('файл компа')
        plt.close()


