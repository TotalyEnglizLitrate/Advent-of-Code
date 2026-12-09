use std::fmt;

#[derive(Debug, Clone, Copy)]
enum Trace {
    Vertical = 2, // |
    Horizontal = 3, // -
    DR = 5, // F
    DL = 7, // 7
    UR = 11, // L
    UL = 13, // J
    Damaged = 0 // .
}

impl Trace {
    fn base_cost(self) -> u64 {
        self as u64
    }
}

impl fmt::Display for Trace {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let c = match self {
            Self::Vertical => '┃',
            Self::Horizontal => '━',
            Self::DR => '┏',
            Self::DL => '┓',
            Self::UR => '┗',
            Self::UL => '┛',
            Self::Damaged => '·',
        };
        write!(f, "{c}")
    }
}

impl From<char> for Trace {
    fn from(value: char) -> Self {
        match value {
            '|' => Self::Vertical,
            '-' => Self::Horizontal,
            'F' => Self::DR,
            '7' => Self::DL,
            'L' => Self::UR,
            'J' => Self::UL,
            '.' => Self::Damaged,
            _ => unreachable!()
        }
    }
}

#[derive(Debug, Clone, Copy)]
enum BoardPos {
    Obstruction, // #
    Trace(Trace)
}

impl BoardPos {
    fn base_cost(self) -> u64 {
        match self {
            Self::Obstruction => 0,
            Self::Trace(t) => t.base_cost(),
        }
    }
}

impl fmt::Display for BoardPos {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::Obstruction => write!(f, "█"),
            Self::Trace(t) => write!(f, "{t}"),
        }
    }
}

fn display_board(board: &[Vec<BoardPos>]) {
    for row in board {
        println!("{}", row.iter().map(|p| p.to_string()).collect::<String>());
    }
    println!();
}

impl From<char> for BoardPos {
    fn from(value: char) -> Self {
        if value == '#' {
            Self::Obstruction
        } else {
            Self::Trace(value.into())
        }
    }
}

// 0 = can't connect, 1 = damaged (maybe), 2 = known shape pointing at us (forced)
// d = direction from us to p
fn classify(p: BoardPos, d: usize) -> u8 {
    match p {
        BoardPos::Trace(Trace::Damaged) => 1,
        BoardPos::Trace(_) if OPEN[domain_of(p).trailing_zeros() as usize][d ^ 1] => 2,
        _ => 0,
    }
}

#[inline]
fn deduce(i: usize, j: usize, board: &[Vec<BoardPos>]) -> Option<char> {
    let (h, w) = (board.len(), board[0].len());
    let mut s = [0u8; 4]; // up, down, left, right
    for d in 0..4 {
        if let Some((ni, nj)) = step(i, j, d, h, w) {
            s[d] = classify(board[ni][nj], d);
        }
    }

    let forced = s.iter().filter(|&&x| x == 2).count();
    let open: [bool; 4] = if forced == 2 {
        s.map(|x| x == 2)          // two known pipes point at us: that's the shape
    } else if s.iter().filter(|&&x| x >= 1).count() == 2 {
        s.map(|x| x >= 1)          // only two possible openings: a pipe must use both
    } else {
        return None;
    };

    // first six OPEN rows are in GLYPHS order
    let shape = OPEN[..6].iter().position(|o| *o == open)?;
    Some(GLYPHS[shape])
}

// cost * (1 + one per tile above + 1000 per tile to the left)
fn print_cost(board: &[Vec<BoardPos>]) -> u64 {
    board
        .iter()
        .enumerate()
        .flat_map(|(i, row)| {
            row.iter().enumerate().map(move |(j, pos)| {
                pos.base_cost() * (1 + i as u64 + 1000 * j as u64)
            })
        })
        .sum()
}

fn part_one(board: &mut Vec<Vec<BoardPos>>) -> u64 {
    loop {
        let mut changes = 0;
        for i in 0..board.len() {
            for j in 0..board[i].len() {
                if let BoardPos::Trace(Trace::Damaged) = board[i][j] {
                    if let Some(c) = deduce(i, j, board) {
                        board[i][j] = c.into();
                        changes += 1;
                    }
                }
            }
        }
        if changes == 0 {
            break;
        }
    }
    print_cost(board)
}

// shape index: 0 |, 1 -, 2 F, 3 7, 4 L, 5 J, 6 none (obstruction)
// openings:     [up, down, left, right]
const GLYPHS: [char; 6] = ['|', '-', 'F', '7', 'L', 'J'];
const OPEN: [[bool; 4]; 7] = [
    [true, true, false, false],
    [false, false, true, true],
    [false, true, false, true],
    [false, true, true, false],
    [true, false, false, true],
    [true, false, true, false],
    [false, false, false, false],
];
const DIRS: [(isize, isize); 4] = [(-1, 0), (1, 0), (0, -1), (0, 1)];

fn domain_of(p: BoardPos) -> u8 {
    match p {
        BoardPos::Obstruction => 1 << 6,
        BoardPos::Trace(Trace::Damaged) => 0b11_1111,
        BoardPos::Trace(Trace::Vertical) => 1 << 0,
        BoardPos::Trace(Trace::Horizontal) => 1 << 1,
        BoardPos::Trace(Trace::DR) => 1 << 2,
        BoardPos::Trace(Trace::DL) => 1 << 3,
        BoardPos::Trace(Trace::UR) => 1 << 4,
        BoardPos::Trace(Trace::UL) => 1 << 5,
    }
}

fn step(i: usize, j: usize, d: usize, h: usize, w: usize) -> Option<(usize, usize)> {
    let (ni, nj) = (i as isize + DIRS[d].0, j as isize + DIRS[d].1);
    (ni >= 0 && nj >= 0 && (ni as usize) < h && (nj as usize) < w)
        .then(|| (ni as usize, nj as usize))
}

// prune each tile's possible shapes until stable, false on contradiction
fn propagate(dom: &mut Vec<Vec<u8>>) -> bool {
    let (h, w) = (dom.len(), dom[0].len());
    loop {
        let mut changed = false;
        for i in 0..h {
            for j in 0..w {
                let old = dom[i][j];
                let mut new = old;
                for d in 0..4 {
                    // can the neighbour be open / closed toward us
                    let (can_open, can_closed) = match step(i, j, d, h, w) {
                        None => (false, true),
                        Some((ni, nj)) => {
                            let nd = dom[ni][nj];
                            let mut o = false;
                            let mut c = false;
                            for s in 0..7 {
                                if nd & (1 << s) != 0 {
                                    if OPEN[s][d ^ 1] {
                                        o = true
                                    } else {
                                        c = true
                                    }
                                }
                            }
                            (o, c)
                        }
                    };
                    for s in 0..7 {
                        if new & (1 << s) != 0 {
                            let ok = if OPEN[s][d] { can_open } else { can_closed };
                            if !ok {
                                new &= !(1 << s);
                            }
                        }
                    }
                }
                if new == 0 {
                    return false;
                }
                if new != old {
                    dom[i][j] = new;
                    changed = true;
                }
            }
        }
        if !changed {
            return true;
        }
    }
}

// true if decided tiles form a closed loop that misses some tiles
fn has_short_loop(dom: &Vec<Vec<u8>>) -> bool {
    let (h, w) = (dom.len(), dom[0].len());
    let total = dom.iter().flatten().filter(|&&d| d != 1 << 6).count();
    let mut seen = vec![vec![false; w]; h];

    for si in 0..h {
        for sj in 0..w {
            let d0 = dom[si][sj];
            if d0.count_ones() != 1 || d0 == 1 << 6 || seen[si][sj] {
                continue;
            }
            let start = (si, sj);
            let (mut pos, mut came_from, mut steps) = (start, usize::MAX, 0usize);
            loop {
                seen[pos.0][pos.1] = true;
                let nd = dom[pos.0][pos.1];
                if nd.count_ones() != 1 {
                    break; // open chain, hit an undecided tile
                }
                let shape = nd.trailing_zeros() as usize;
                let Some(d) = (0..4).find(|&d| OPEN[shape][d] && d != came_from) else {
                    break;
                };
                let Some(next) = step(pos.0, pos.1, d, h, w) else {
                    break;
                };
                came_from = d ^ 1;
                steps += 1;
                if next == start {
                    if steps < total {
                        return true; // closed loop that misses some tiles
                    }
                    break;
                }
                pos = next;
            }
        }
    }
    false
}

fn solve(mut dom: Vec<Vec<u8>>) -> Option<Vec<Vec<u8>>> {
    if !propagate(&mut dom) || has_short_loop(&dom) {
        return None;
    }
    // most constrained undecided tile
    let mut best: Option<(usize, usize, u32)> = None;
    for i in 0..dom.len() {
        for j in 0..dom[i].len() {
            let n = dom[i][j].count_ones();
            if n > 1 && best.map_or(true, |b| n < b.2) {
                best = Some((i, j, n));
            }
        }
    }
    // all decided + propagated = disjoint loops, and no short loop means just one
    let Some((i, j, _)) = best else {
        return Some(dom);
    };
    for s in 0..7 {
        if dom[i][j] & (1 << s) != 0 {
            let mut next = dom.clone();
            next[i][j] = 1 << s;
            if let Some(sol) = solve(next) {
                return Some(sol);
            }
        }
    }
    None
}

fn part_two(board: &Vec<Vec<BoardPos>>) -> u64 {
    let mut dom: Vec<Vec<u8>> = board
        .iter()
        .map(|row| row.iter().map(|&p| domain_of(p)).collect())
        .collect();

    assert!(propagate(&mut dom), "contradiction during initial propagation");

    let sol = solve(dom).expect("no single loop exists");
    let solved: Vec<Vec<BoardPos>> = sol
        .iter()
        .map(|row| {
            row.iter()
                .map(|&d| GLYPHS.get(d.trailing_zeros() as usize).map_or('#', |&c| c).into())
                .collect()
        })
        .collect();
    display_board(&solved);
    print_cost(&solved)
}

fn main() {
    let mut data: Vec<Vec<BoardPos>> = include_str!("input")
        .trim()
        .split('\n')
        .map(|line| line.chars().map(|c| c.into()).collect())
        .collect();

    println!("part 1: {}", part_one(&mut data));
    println!("part 2: {}", part_two(&data));
}
