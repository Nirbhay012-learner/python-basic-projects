import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\NIRBHAY BARANWAL\OneDrive\Desktop\python\matplotlib\netflix_titles.csv")

#to clearn duplicates data
df=df.dropna(subset=['show_id','type','title','director','cast','country','date_added','release_year','rating','duration','listed_in','description'])

#bar chart to analyze no. of movies vs tvshows
type_counts=df['type'].value_counts()

plt.bar(type_counts.index,type_counts.values,color=['skyblue','orange'])
plt.title('number of movies vs TV shows on netfix')
plt.xlabel('Type')
plt.ylabel("count")
plt.tight_layout()
plt.show()
plt.savefig("movies_vs_tvshows.png")

#pie chart to take rating overview 
rating_counts=df['rating'].value_counts()
plt.pie(rating_counts,labels=rating_counts.index,autopct="%1.1f%%")
plt.title("rating overview")
plt.tight_layout()
plt.show()
plt.savefig("rating_overview.png")

#histtogram to get the movies duration
movie_df=df[df['type']=='Movie'].copy()
movie_df['duration_int']= movie_df['duration'].str.replace('min','').astype(int)
plt.hist(movie_df['duration_int'],bins=30,color='purple',edgecolor='black')
plt.title("Distribution of Movies over time")
plt.xlabel('duration in mins')
plt.ylabel('number of movies')
plt.tight_layout()
plt.show()
plt.savefig("Movies duration time ")

#release year vs number of 
release_counts=df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_counts.index,release_counts.values,marker='o',color='red')
plt.title("release year vs count")
plt.xlabel("duration in minutes")
plt.ylabel("number of movies")
plt.tight_layout()
plt.savefig("movie_duration.png")
plt.show()

country_counts=df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(country_counts.index,country_counts.values,color='teal')
plt.title("top ten country with number of shows")
plt.xlabel("number of shows")
plt.ylabel("country name")
plt.tight_layout()
plt.savefig("topcountryshow.png")
plt.show()