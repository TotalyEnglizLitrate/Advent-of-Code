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
            Self::Vertical => '|',
            Self::Horizontal => '-',
            Self::DR => 'F',
            Self::DL => '7',
            Self::UR => 'L',
            Self::UL => 'J',
            Self::Damaged => '.',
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
            Self::Obstruction => write!(f, "#"),
            Self::Trace(t) => write!(f, "{t}"),
        }
    }
}

fn display_board(board: &[Vec<BoardPos>]) {
    println!("{}\n",
    board
        .iter()
        .map(|row| row.iter().map(|p| p.to_string()).collect::<String>())
        .collect::<Vec<_>>()
        .join("\n")
    );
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
fn classify(p: BoardPos, pointing: &[Trace]) -> u8 {
    match p {
        BoardPos::Trace(Trace::Damaged) => 1,
        BoardPos::Trace(t) if pointing.iter().any(|s| std::mem::discriminant(s) == std::mem::discriminant(&t)) => 2,
        _ => 0,
    }
}

#[inline]
fn deduce(i: usize, j: usize, board: &[Vec<BoardPos>]) -> Option<char> {
    use Trace::*;
    let mut s = [0u8; 4]; // up, down, left, right
    if i > 0                  { s[0] = classify(board[i - 1][j], &[Vertical, DR, DL]); }
    if i + 1 < board.len()    { s[1] = classify(board[i + 1][j], &[Vertical, UR, UL]); }
    if j > 0                  { s[2] = classify(board[i][j - 1], &[Horizontal, UR, DR]); }
    if j + 1 < board[i].len() { s[3] = classify(board[i][j + 1], &[Horizontal, UL, DL]); }

    let forced = s.iter().filter(|&&x| x == 2).count();
    let open: [bool; 4] = if forced == 2 {
        s.map(|x| x == 2)          // two known pipes point at us: that's the shape
    } else if s.iter().filter(|&&x| x >= 1).count() == 2 {
        s.map(|x| x >= 1)          // only two possible openings: a pipe must use both
    } else {
        return None;
    };

    match open {
        [true, true, false, false] => Some('|'),
        [false, false, true, true] => Some('-'),
        [true, false, true, false] => Some('J'),
        [true, false, false, true] => Some('L'),
        [false, true, true, false] => Some('7'),
        [false, true, false, true] => Some('F'),
        _ => None,
    }
}

#[inline]
fn print_cost(board: &[Vec<BoardPos>]) -> u64 {
    board
        .iter()
        .enumerate()
        .flat_map(|(i, row)| {
            row.iter().enumerate().map(move |(j, pos)| {
                // 1 + one per tile above + 1000 per tile to the left
                let factor = 1 + i as u64 + 1000 * j as u64;
                pos.base_cost() * factor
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
    display_board(board);
    print_cost(board)
}

fn main() {
    let mut data: Vec<Vec<BoardPos>> = include_str!("input")
        .trim()
        .split("\n")
        .map(
            |line|
            line
                .chars()
                .map(|c| c.into())
                .collect()
        ).collect();
    println!("{}", part_one(&mut data));
}
