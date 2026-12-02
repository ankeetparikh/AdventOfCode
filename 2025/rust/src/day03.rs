use std::fs;

fn solve(filename: &str) {
  let content = fs::read_to_string(filename).unwrap();
  let content: Vec<Vec<i64>> = content.split("\n")
    .map(|line| line.chars().map(|c| c.to_digit(10).unwrap() as i64).collect())
    .collect();

  let mut p1 = 0;
  for a in &content {
    let n = a.len();
    let mut best = 0;
    for i in 0..n {
      for j in i + 1..n {
        best = std::cmp::max(best, 10 * a[i] + a[j])
      }
    }
    p1 += best
  }
  println!("Part 1: {p1}");


  let mut p2 = 0;
  for a in &content {
    let n = a.len();
    let mut i = 0;
    let mut rem = 12;
    let mut t = 0;
    loop {
      let v = *&a[i..n - rem + 1].iter().max().unwrap();
      t = 10 * t + v;
      let j = &a[i..].iter().position(|x| x == v).unwrap() + i;
      if rem == 1 { break; }
      else {
        i = j + 1;
        rem -= 1;
      }
    }
    p2 += t;
  }

  println!("Part 2: {p2}")
}

pub fn main() {
  solve("../inputs/day03_sample.txt");
  solve("../inputs/day03_actual.txt");
}