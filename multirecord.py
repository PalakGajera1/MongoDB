import pymongo
myclient=pymongo.MongoClient("mongodb://localhost:27017")
mydb=myclient["mydatabase"]
mycol=mydb["customers"]

mylist=[
  {"name":"rohn","address":"baroda"},
  {"name":"peter","address":"surat"},
  {"name":"john","address":"chennai"},
  {"name":"Sandy","address":"Ocean"},
  {"name":"Betty","address":"bhuj"},
  {"name":"Richard","address":"keral"},
  {"name":"Susan","address":"ahemdabad"}
]

x=mycol.insert_many(mylist)
print(x.inserted_ids)