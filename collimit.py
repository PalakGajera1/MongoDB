import pymongo

myclient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=myclient["mydatabase"]
mycol=mydb["customers"]

result=mycol.find().limit(5)

for x in result:
    print(x)