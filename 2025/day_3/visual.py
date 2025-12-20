import time
from rich.console import Console
from rich.text import Text

data = [x.strip() for x in open("input").readlines()]
console = Console()

def print_transient(x, orig, idx=None):
    removed = []
    i = j = 0
    while i < len(orig) and j < len(x):
        if orig[i] == x[j]:
            i += 1
            j += 1
        else:
            removed.append(i)
            i += 1

    result = []
    removed_set = set(removed)
    for index in range(len(orig)):
        if index in removed_set:
            result.append('_')
        else:
            result.append(orig[index])

    # Optionally highlight the current index
    if idx is not None and idx < len(orig):
        result[idx] = f"[bold cyan]{result[idx]}[/bold cyan]"  # Highlight the removed digit

    text = Text.from_markup(''.join(result))
    console.print(text, end='\r')
    console.file.flush()
    time.sleep(0.05)

def max_val(x, digits, progress=True):
    if progress:
        console.print(f"Processing: {x}")
    stack = []
    to_remove = len(x) - digits

    for idx, digit in enumerate(x):
        while stack and stack[-1] < digit and to_remove > 0:
            stack.pop()
            to_remove -= 1
            if progress:
                print_transient(stack + [digit], x, idx)
        else:
            if progress:
                print_transient(stack + [digit], x, idx)
        stack.append(digit)

    ret = int(''.join(stack[:digits]))
    if progress:
        console.print(' ' * len(x), end='\r')
        console.print(ret)
    return ret

sum1 = sum2 = 0
for line in data:
    # sum1 += max_val(line, 2)
    sum2 += max_val(line, 12)

print(sum1)
