use std::collections::{BTreeMap, HashMap};

#[derive(Debug, Clone)]
enum Position {
    Known((i32, i32)),
    RelativeTo(String, (i32, i32)),
    Between(String, String),
}

fn parse_line(input: &str) -> (String, Position) {
    let parts = input.split_whitespace().collect::<Vec<&str>>();
    assert_eq!(parts[1], "is");
    let parse_coords = |coord: &str| {
        let out = coord
            .split(",")
            .map(|x| x.parse().unwrap())
            .collect::<Vec<i32>>();
        assert_eq!(out.len(), 2);
        (out[0], out[1])
    };
    (
        parts[0].into(),
        if parts[2] == "at" {
            Position::Known(parse_coords(parts[3]))
        } else if parts[2] == "between" {
            Position::Between(parts[3].to_owned(), parts[5].to_owned())
        } else {
            Position::RelativeTo(parts[4].to_owned(), parse_coords(parts[2]))
        },
    )
}

#[derive(Clone, Debug, Default)]
struct Expr {
    c: (f64, f64),
    t: BTreeMap<String, f64>,
}

impl Expr {
    fn sym(n: &str) -> Self {
        Expr { c: (0.0, 0.0), t: BTreeMap::from([(n.to_string(), 1.0)]) }
    }
    fn cst(p: (i32, i32)) -> Self {
        Expr { c: (p.0 as f64, p.1 as f64), t: BTreeMap::new() }
    }
    /// self += k * o
    fn add(&mut self, o: &Expr, k: f64) {
        self.c.0 += k * o.c.0;
        self.c.1 += k * o.c.1;
        for (s, v) in &o.t {
            *self.t.entry(s.clone()).or_insert(0.0) += k * v;
        }
        self.t.retain(|_, v| v.abs() > 1e-9);
    }
    /// replace symbol s by val
    fn subst(&mut self, s: &str, val: &Expr) {
        if let Some(k) = self.t.remove(s) {
            self.add(val, k);
        }
    }
}

fn main() {
    let data = include_str!("input").trim();
    let lines: Vec<(String, Position)> = data.lines().map(|l| parse_line(l.trim())).collect();

    // solved symbols, each expressed only in terms of still-free symbols
    let mut sol: HashMap<String, Expr> = HashMap::new();

    for (a, p) in &lines {
        // build the equation as expr == 0
        let mut e = Expr::default();
        match p {
            Position::Known(q) => {
                e.add(&Expr::sym(a), 1.0);
                e.add(&Expr::cst(*q), -1.0);
            }
            Position::RelativeTo(b, d) => {
                e.add(&Expr::sym(a), 1.0);
                e.add(&Expr::sym(b), -1.0);
                e.add(&Expr::cst(*d), -1.0);
            }
            Position::Between(b, c) => {
                e.add(&Expr::sym(a), 2.0);
                e.add(&Expr::sym(b), -1.0);
                e.add(&Expr::sym(c), -1.0);
            }
        }

        // apply everything already solved
        for (s, v) in &sol {
            e.subst(s, v);
        }

        if e.t.is_empty() {
            if e.c.0.abs() > 1e-6 || e.c.1.abs() > 1e-6 {
                println!("warning: inconsistent equation at line for {a}");
            }
            continue; // redundant equation
        }

        // pivot on the symbol with the largest coefficient
        let (s, k) = e.t.iter()
            .max_by(|x, y| x.1.abs().partial_cmp(&y.1.abs()).unwrap())
            .map(|(s, k)| (s.clone(), *k))
            .unwrap();
        let mut val = Expr::default();
        val.add(&e, -1.0 / k);
        val.t.remove(&s); // the -1·s term; s = everything else

        // keep earlier solutions free of s
        for v in sol.values_mut() {
            v.subst(&s, &val);
        }
        sol.insert(s, val);
    }

    for name in ["SHOVEL", "X"] {
        let mut e = Expr::sym(name);
        for (s, v) in &sol {
            e.subst(s, v);
        }
        if e.t.is_empty() {
            println!("{name} = ({}, {})", e.c.0.round() as i64, e.c.1.round() as i64);
        } else {
            println!("{name} still depends on {:?}", e.t.keys().collect::<Vec<_>>());
        }
    }
}
