const fs = require('node:fs');


function getCollectionName() {
  return "day01";
}

function getCollection() {
  return db[getCollectionName()];
}

function loadContent(fileName) {
  const coll = getCollection();
  coll.drop();
  const content = fs.readFileSync(fileName, 'utf8');  
  const doc = {_id: fileName, data: content };
  coll.insertOne(doc);
}

function solve(fileName) {
  loadContent(fileName)

  const pipeline = [
    { 
      '$project': {
        '_id': 0, 
        'nums': { 
          '$map': {
            'input': { '$split': [ { '$trim': { 'input': '$data' } } , '\n' ] }, 
            'in': { '$toInt': '$$this' }
          } 
        } 
      }
    },
    {
      '$unwind': '$nums'
    },
    {
      '$sortByCount': '$nums'
    },
    {
      '$group': {
        '_id': null,
        'nums': { '$push': "$_id" },
      }
    },
    {
      '$project': {
        'Part 1:': { '$multiply': [{'$arrayElemAt': ['$nums', 0] }, {'$arrayElemAt': ['$nums', 1] }, {'$arrayElemAt': ['$nums', 2] }]},
        'Part 2:': { '$multiply': [{'$arrayElemAt': ['$nums', -3] }, {'$arrayElemAt': ['$nums', -2] }, {'$arrayElemAt': ['$nums', -1] }]}
      }
    }
  ];

  print(pipeline)

  const result = getCollection().aggregate(pipeline);
  print(result)
}

solve("../inputs/day01_sample.txt")
solve("../inputs/day01_actual.txt")





