use std::fs;
use std::collections::HashSet;

fn solve(filename: &str) {
  let content = fs::read_to_string(filename).unwrap().replace("\n", "");
  
  let mut invalids_p1 = HashSet::new();
  let mut invalids_p2 = HashSet::new();
  for range_str in content.split(",") {
    let v: Vec<i64> = range_str.split("-").map(|x| x.parse().unwrap()).collect();
    let mut p10 = 10;
    for x in 1.. {
      if x == p10 { p10 *= 10; }
      let xx = x * p10 + x;
      if v[0] <= xx && xx <= v[1] {
        invalids_p1.insert(xx);
      }

      let mut yy = xx;
      loop {
        if v[1] < yy { break; }
        if v[0] <= yy {
          invalids_p2.insert(yy);
        }
        yy = yy * p10 + x;
      }

      if v[1] < xx {
        break;
      }
    }
  }

  println!("Part 1: {}", invalids_p1.iter().sum::<i64>());
  println!("Part 2: {}", invalids_p2.iter().sum::<i64>());
}

pub fn main() {
  solve("../inputs/day02_sample.txt");
  solve("../inputs/day02_actual.txt");
}