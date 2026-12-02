use std::fs;

fn solve(filename: &str) {
  let content = fs::read_to_string(filename).unwrap();
  let mut x = 50;
  let mut p1 = 0;
  let mut p2 = 0;
  for line in content.split("\n") {
    let dir = &line[0..1];
    let dis: i32 = line[1..].parse().unwrap();
    let prev_x = x;

    if dir == "L" { x -= dis; }
    else { x += dis; }

    if x % 100 == 0 { p1 += 1; }
    
    let mn = x.min(prev_x);
    let mx = x.max(prev_x);
    p2 += mx.div_euclid(100) - (mn - 1).div_euclid(100);
    if prev_x % 100 == 0 { p2 -= 1; }

  }
  println!("Part 1: {p1}");
  println!("Part 2: {p2}");
}

pub fn main() {
  solve("../inputs/day01_sample.txt");
  solve("../inputs/day01_actual.txt");
}