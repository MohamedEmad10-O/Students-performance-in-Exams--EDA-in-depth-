import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns

# intialize Data
df = pd.read_csv("StudentsPerformance.csv")

# Create a Total Score for all subject:   
df["Total Score"] = df['math score'] + df['reading score'] + df['writing score']

# Converting score from int --> float
df['math score'] = pd.to_numeric(df['math score'], downcast='float')

# Printing Averege of Score of Subject:
print(f"Average of math score is:{np.mean(df['math score'])}")
print(f"Average of reading score is:{np.mean(df['reading score'])}")
print(f"Average of writing score is:{np.mean(df['writing score'])}")
print(f"Average of toatl score is:{np.mean(df['Total Score'])}")

# Plots Show distribution Score of Subject:
plt.rcParams['axes.facecolor'] = 'b3ffff'
plt.rcParams['figure.facecolor'] = 'b3ffff'
plt.figure(figsize=(13,7))

plt.subplot(1,4,1)
plt.title("MATH SCORES")
sns.violinplot(y='math score', data = df, color= 'red', linewidth=3 )

plt.subplot(1,4,2)
plt.title("READING SCORE")
sns.violinplot(y='reading score', data = df, color= 'green', linewidth=3 )

plt.subplot(1,4,3)
plt.title("WRITING SCORE")
sns.violinplot(y='writing score', data = df, color= 'blue', linewidth=3 )

# plt.show()

# 
plt.rcParams['axes.facecolor'] = 'e6ecff'
plt.rcParams['figure.facecolor'] = 'e6ecff'
plt.figure(figsize=(18,8))

plt.subplot(1,4,1)
plt.title("MATH SCORES")
sns.barplot(x= 'test preparation course', y='math score', data = df, hue='gender', 
            palette='seismic',**{'hatch':'*','alpha':0.6 , 'linewidth':2} )

plt.subplot(1,4,2)
plt.title("READING SCORE")
sns.barplot(x= 'test preparation course', y='reading score', data = df, hue='gender', 
            palette='seismic',**{'hatch':'.','alpha':0.8 , 'linewidth':2} )

plt.subplot(1,4,3)
plt.title("WRITING SCORE")
sns.barplot(x= 'test preparation course', y='writing score', data = df, hue='gender', 
            palette='seismic',**{'hatch':'x','linewidth':2} )
# plt.show()

# # 
plt.rcParams['axes.facecolor'] = "#ffe5e5"
plt.rcParams['figure.facecolor'] = "#ffe5e5"

sns.pairplot(data=df, hue='gender', plot_kws={'alpha':.3} , palette='hot_r')
# plt.show()

#
corr = df.corr(numeric_only=True)
mask = np.zeros_like(corr)
mask[np.triu_indices_from(mask)] = True
with sns.axes_style('white'):
    f, ax = plt.subplots(figsize=(5,5))
    ax = sns.heatmap(corr, mask=mask, square=True , linewidths=.8, cmap="autumn", annot=True )
# plt.show()

plt.rcParams['figure.facecolor'] = '#ccffda' 
plt.rcParams['axes.facecolor'] = '#ccffda'
plt.figure(figsize=(10,6))

plt.subplot(1,3,1)
plt.title("MATH SCORES")
sns.barplot(x ='test preparation course', y = 'math score', data= df, 
            palette="viridis",edgecolor= 'black' , hue='lunch',
            **{'hatch': '/', 'linewidth':2, })

plt.subplot(1,3,2)
plt.title("READING SCORES")
sns.barplot(x ='test preparation course', y = 'reading score', data= df, 
            palette="viridis",edgecolor= 'black' , hue='lunch',
            **{'hatch': '|','linewidth':2, 'linestyle': ":" })

plt.subplot(1,3,3)
plt.title("WRITINseismicG SCORES")
sns.barplot(x ='test preparation course', y = 'writing score', data= df, 
            palette="viridis",edgecolor= 'black' , hue='lunch',
            **{'hatch': '-', 'linewidth':2, 'linestyle': "--"  })

# plt.show()
print("===================")
print(df['math score'].max())
print(df['reading score'].max())
print(df['writing score'].max())
print(df['Total Score'].max())

# Checking out the toppers.
The_Toppers = df[(df['math score'] > 90) & (df['reading score'] > 90) & (df['writing score'] > 90)]\
    .sort_values(['Total Score'] , ascending=False)
print(The_Toppers)

# The first two toppers are either geniuses or they did some malpractice 
# as their test preparation course was none.

plt.rcParams['figure.facecolor'] = '#ffffe6'
plt.figure(figsize=(10,6))

plt.subplot(1,3,1)
plt.rcParams['axes.facecolor'] = '#ffcccc'
plt.title("MATH SCORES")
sns.barplot(x='race/ethnicity' , y='math score', hue='gender',data=df,palette='Reds_r', 
            edgecolor='#ff0000',**{'alpha':0.8,'linewidth':2})


plt.subplot(1,3,2)
plt.rcParams['axes.facecolor'] = "#ccffcc"
plt.title("READING SCORES")
sns.barplot(x='race/ethnicity' , y='reading score', hue='gender',data=df,palette='Reds_r', 
            edgecolor='green',**{'alpha':0.8,'linewidth':2})


plt.subplot(1,3,3)
plt.rcParams['axes.facecolor'] = "#e6e6ff"
plt.title("WRITINseismicG SCORES")
sns.barplot(x='race/ethnicity' , y='writing score', hue='gender',data=df,palette='Reds_r', 
            edgecolor='blue',**{'alpha':0.8,'linewidth':2})

# plt.show()

# The plot shows in depth how people score from different groups.
plt.rcParams['figure.facecolor'] = "#ffffe6"
plt.rcParams['axes.facecolor'] = "#ffffe6"
plt.figure(figsize=(12,6))
plt.title('PARENTS LEVEL OF EDUCATION')
sns.countplot(x= 'parental level of education' , data=df, hue = 'parental level of education' , palette="inferno")
plt.tight_layout()
# plt.show()

# Thw above plot shows most of the parents went to some college or had associate's degree
#  and there are very less people who had higher studies.

plt.rcParams['figure.facecolor'] = "#ffe6f9"
plt.rcParams['axes.facecolor'] = "#ffe6f9"
plt.figure(figsize=(12,6))
plt.title('PARENTS LEVEL OF EDUCATION vs CHILDREN\'s TOTAL SCORE')
sns.barplot(x=df['parental level of education'] ,y='Total Score' ,data=df , palette='magma')
plt.tight_layout()
plt.show()