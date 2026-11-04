#to recognise group by keywords are for each, find/count

#reviews.groupby('points').price.min()
#reviews.groupby('winery').apply(lambda df: df.title.iloc[0]) #group by winery, lambda is a small func of df, select first title of df
#idxmax - find the index of the row having max value
#reviews.groupby(['country']).price.agg([len, min, max])

#“How many reviews did each reviewer write?”✅ groupby
#“How many reviews are there in the entire dataset?”❌ No groupby needed.

#.agg()- aggregate func=It is used when you want to perform one or more calculations on your grouped data.
#reviews.groupby('variety').price.agg(['min', 'max'])=> find min and max price at same time
"""
SQL	Pandas
DESC	ascending=False
ASC	ascending=True
"""
#in pandas instead of avg we use mean()