#.dtype =>to find the type of data of col
#float64 means that it's using a 64-bit floating point number
#to change the datatype of column from one to another use .astype()
#reviews.points.astype("float64")
#for index data type => reviews.index.dtype

#MISSING VALUES -Entries missing values are given the value NaN, short for "Not a Number". For technical reasons these NaN values are always of the float64 dtype.
#pd.isnull() (or its companion pd.notnull()).
#reviews[pd.isnull(reviews.country)]

#fillna()= method to replace the missing values
#reviews.region.fillna("unknow") now instead of nan in col region it will be replaced by unknown

#replacing the values
#reviews.region.replace("kota","jaipur")



dtype = reviews.points.dtype
point_strings = reviews.points.astype("str")
n_missing_prices = reviews.price.isnull().sum()