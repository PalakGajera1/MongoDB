import pymongo

myclient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=myclient["mydatabase"]
mycol=mydb["customers"]

mydoc=mycol.find().sort("name",1)  #-1 for descending , 1 for ascending
for x in mydoc:
    print(x)

# mydocs=mycol.find().sort("address")
# for y in mydocs:
#     print(y)