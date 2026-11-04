#rename func is used to change the index/col name
#reviews.rename(columns={"points":"score"})
#reviews.rename(index={0:"first",1:"second"})

#renaming axis name 
#reviews.rename_axis("wines",axis="rows")rename_axis("fields",axis="column")

#COMBINING=> concat(), join(), and merge()
#merge()-combine on basis of common col
#join()-combine on basis of common index
#concat()-combine df (vertcially/horizontally)


"""
candaian_youtuber=pd.read_csv("../input/youtube-new/CAvideos.csv")
british_youtuber=pd.read_csv("../input/youtube-new/GBvideos.csv")
pd.concat([candaian_youtuber,british_youtuber])
"""

#left = canadian_youtube.set_index(['title', 'trending_date'])
#right = british_youtube.set_index(['title', 'trending_date'])

#left.join(right, lsuffix='_CAN', rsuffix='_UK')