import pymongo

myclient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=myclient["mydatabase"]
mycol=mydb["customers"]

# qry={"address":"Mountain 21"}
# newqry={"$set":{"address":"surat"}}
# mycol.update_one(qry,newqry)

# for x in mycol.find():
#     print(x)

qry={"address":{"$regex":"^O"}}
newqry={"$set":{"name":"minnie"}}

x=mycol.update_many(qry,newqry)
print(x.modified_count,"update documents")