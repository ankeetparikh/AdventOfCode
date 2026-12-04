const fs = require('node:fs');


function getCollectionName() {
  return "day02";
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
  ];

  print(pipeline)

  const result = getCollection().aggregate(pipeline);
  print(result)
}

solve("../inputs/day02_sample.txt")
// solve("../inputs/day01_actual.txt")





