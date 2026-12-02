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

function ivanPipeline() {
  const pipeline = [
    { 
      '$project': {
        '_id': 0, 
        'rotates': { 
          '$map': {
            'input': { '$split': [ '$data', '\n' ] }, 
            'in': {
              'dir': { 
                '$substrBytes': [ '$$this', 0, 1 ]
              }, 
              'count': { '$toInt': { '$substrBytes': [ '$$this', 1, 100 ] } } 
            } 
          } 
        } 
      }
    },
    {
    '$project': {
      'zeroes': { '$size': { '$filter': {
            'input': {
              '$reduce': {
                'input': '$rotates', 
                'initialValue': [ 50 ], 
                'in': {
                  '$let': {
                    'vars': {
                      'newValue': { '$mod': [
                          { '$add': [
                              { '$last': '$$value'
                              }, {
                                '$cond': {
                                  'if': { '$eq': [ 'R', '$$this.dir' ] }, 
                                  'then': '$$this.count', 
                                  'else': { '$multiply': [ -1, '$$this.count' ] } }
                              }, 100
                            ]
                          }, 100 ] } }, 
                    'in': { '$concatArrays': [ '$$value', [ '$$newValue' ] ] } } } 
              }
            }, 
            'cond': { '$eq': [ '$$this', 0 ] } } } } } }
  ];
  return pipeline;
}

function solve(fileName) {
  loadContent(fileName)

  const pipeline = [
    { 
      '$project': {
        '_id': 0, 
        'rotates': { 
          '$map': {
            'input': { '$split': [ '$data', '\n' ] }, 
            'in': {
              'dir': { 
                '$substrBytes': [ '$$this', 0, 1 ]
              }, 
              'count': { '$toInt': { '$substrBytes': [ '$$this', 1, 100 ] } } 
            } 
          } 
        } 
      }
    },
    { 
      '$project': {
        'movements': { 
          '$map': {
            'input': '$rotates', 
            'in': {
              '$multiply': ['$$this.count', { '$cond': [{'$eq': ['R', '$$this.dir']}, 1, -1] }]
            } 
          } 
        } 
      }
    },
    // {
    //   '$project': {
    //     'positions': {
    //       '$reduce': {
    //         'input': '$rotates',
    //         'initialValue': [50],
    //         'in': {
    //           '$concatArrays': [ '$$value', [ '$$this.count' ] ]
    //         }
    //       }
    //     }
    //   }
    // }
    // {
    //   '$project': {
    //     'locs': {
    //           '$reduce': {
    //             'input': '$rotates', 
    //             'initialValue': [ 50 ], 
    //             'in': {
    //               '$let': {
    //                 'vars': {
    //                   'newValue': { '$mod': [
    //                       { '$add': [
    //                           { '$last': '$$value'}, 
    //                           {
    //                             '$cond': {
    //                               'if': { '$eq': [ 'R', '$$this.dir' ] }, 
    //                               'then': '$$this.count', 
    //                               'else': { '$multiply': [ -1, '$$this.count' ] } }
    //                           }, 
    //                           100
    //                         ]
    //                       }, 100 ] } }, 
    //                 'in': { '$concatArrays': [ '$$value', [ '$$newValue' ] ] } } } 
    //           }
    //         }
    //   }
    // }
  ];

  const result = getCollection().aggregate(pipeline);
  print(result)
}

solve("../../inputs/day01_sample.txt")
// solve("../../inputs/day01_actual.txt")





