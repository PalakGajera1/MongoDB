import pymongo

myclient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=myclient["students"]
mycol=mydb["courses"]
mycol.drop()