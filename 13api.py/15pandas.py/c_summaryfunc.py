#describe func provides summary of attributes
#database = reviews
#reviews.salary.describe()    salary col name
#reviews.salary.mean()
#reviews.taster_name.unique()    To see a list of unique values 
#reviews.taster_name.value_counts()

#map-we often have a need for creating new representations from existing data, or for transforming data from the format it is in now to the format that we want it to be in later
"""
def remean_points(row):
    row.points = row.points - review_points_mean
    return row

reviews.apply(remean_points, axis='columns')
"""
#reviews.head(1) gives the first row