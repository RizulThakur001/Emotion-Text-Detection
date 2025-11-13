import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('emotion_dataset_raw.csv')
df.head()
df['Emotion'].value_counts( )

sns.countplot(x='Emotion',data=df)

import neattext.functions as nfx
df['Clean_Text']=df['Text'].apply(nfx.remove_userhandles)

dir(nfx)

df['Clean_Text']=df['Clean_Text'].apply(nfx.remove_stopwords)

df

x=df['Clean_Text']
y=df['Emotion']

from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer


pipe_lr=Pipeline([('cv',CountVectorizer()),('lr',LogisticRegression())])
pipe_lr.fit(x_train,y_train)
pipe_lr.score(x_test,y_test)


pipe_svm=Pipeline([('cv',CountVectorizer()),('svm',SVC(kernel='rbf',C=10))])
pipe_svm.fit(x_train,y_train)
pipe_svm.score(x_test,y_test)


pipe_rf=Pipeline([('cv',CountVectorizer()),('rf',RandomForestClassifier(n_estimators=10))])
pipe_rf.fit(x_train,y_train)
pipe_rf.score(x_test,y_test)


import joblib
pipeline_file=open('emotion_classifier_pipe_lr_1.pkl','wb')
joblib.dump(pipe_lr,pipeline_file)
pipeline_file.close()


