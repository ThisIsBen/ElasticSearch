


from elasticsearch import Elasticsearch

# Connect using plain HTTP
es = Elasticsearch("http://localhost:9200")

# ----------Only requred for first time setup----------
# Create an index
# es.indices.create(index="kd-index")


# ----------Only requred for elastic search content setup----------
# # Index a document
# es.index(index="kd-index", id=3, document={"title": "LBJ", "content": "Peter is a Pig."})



# # Search: Print out all the details of the search response
# response = es.search(index="kd-index", query={"match": {"content": "This"}})
# print(response)



# Search 
response = es.search(
    index="kd-index",
    query={"match": {"content": "This"}},
    #For all documents in the index # query={"match_all": {}},
    size=1000  # Adjust size as needed
)

# Only print the _id, _source of each hit document
for hit in response["hits"]["hits"]:
    print(f"_id:{hit['_id']}, _source: {hit['_source']}")


