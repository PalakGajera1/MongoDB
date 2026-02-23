import pymongo

myclient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=myclient["mydatabase"]
mycol=mydb["customers"]

myquery={"address":"rajkot"}
mycol.delete_one(myquery)