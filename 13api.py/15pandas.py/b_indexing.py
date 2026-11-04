#review is the df name 
#reviews is used to access the col value in the data frame
#reviews['country'] for dictionary
#reviews.country for df
#reviews['country'][0] to get country col first value

#INDEX BASED SELECTION- loc(label-based selection) and iloc(integer-location.) is used

#reviews.iloc[0]
#reviews.iloc[:,0]
#reviews.iloc[1:3, 0]select just the second and third entries
#df = reviews.iloc[:100][["country","variety"]] double brackets coz of multiple col


#LABEL BASED INDEXING 
#reviews.loc[0, "country"]
#to set the index name
#reviews.set_index("title")
#reviews.loc[(reviews.country == 'Italy') | (reviews.points >= 90)] we use pipe(|)means or; & and, ~ not
#reviews.loc[reviews.country.isin(['Italy', 'France'])] isin is lets you select data whose value "is in" a list of values

"""
| Index | Name |
| ----: | ---- |
|    10 | A    |
|    20 | B    |
|    30 | C    |
|    40 | D    |

df.loc[20]

➡️ Gives B, because 20 is the index label.

But:

df.iloc[1]

➡️ Gives B, because B is at position 1.
reviews.iloc[:100]   # 100 rows: 0 → 99
reviews.loc[0:99]    # 100 rows: 0 → 99This is particularly confusing when the DataFrame index is a simple numerical list, e.g. 0,...,1000. In this case df.iloc[0:1000] will return 1000 entries, while df.loc[0:1000] return 1001 of them! To get 1000 elements using loc, you will need to go one lower and ask for df.iloc[0:999].
"""