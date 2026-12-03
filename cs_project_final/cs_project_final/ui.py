import os
from time import sleep

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.columns import Columns
    from rich.align import Align
    from rich.prompt import Prompt
    from rich.text import Text
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich import box
    RICH = True
except ImportError:
    RICH = False

console = Console() if RICH else None
THEMES = {
    "start":   {"primary": "bright_white",   "accent": "white",   "icon": "🏛", "name": "Garcia-Thomas-Lee Law Firm"},
    "lawyer":  {"primary": "bright_blue",    "accent": "cyan",    "icon": "⚖ ", "name": "Lawyer Portal"},
    "manager": {"primary": "bright_magenta", "accent": "magenta", "icon": "🗂 ", "name": "Manager Portal"},
    "finance": {"primary": "bright_green",   "accent": "green",   "icon": "💰", "name": "Finance Portal"},
}

PROFIT_COLOR = "bright_green"
LOSS_COLOR = "bright_red"
NEUTRAL_COLOR = "yellow"

def _theme(key):
    return THEMES.get(key, THEMES["start"])

def format_currency(value):
    return f"₹{float(value or 0):,.2f}"

def format_date(date_obj):
    if hasattr(date_obj, "strftime"):
        return date_obj.strftime("%Y-%m-%d")
    return str(date_obj)

def clear():
    if RICH:
        console.clear()
    else:
        os.system("cls" if os.name == "nt" else "clear")

def banner(theme_key, art_text=None, subtitle=None):
    theme = _theme(theme_key)
    if not RICH:
        print(art_text or f"== {theme['name']} ==")
        if subtitle:
            print(subtitle)
        return
    if art_text:
        console.print(Align.center(Text(art_text, style=f"bold {theme['primary']}")))
    else:
        title = Text(f"{theme['icon']} {theme['name']} {theme['icon']}", style=f"bold {theme['primary']}")
        console.print(Panel(Align.center(title), border_style=theme["primary"], box=box.DOUBLE))
    if subtitle:
        console.print(Align.center(Text(subtitle, style=f"italic {theme['accent']}")))
    console.print()

def header(title, subtitle="", theme_key="start"):
    theme = _theme(theme_key)
    if not RICH:
        print(f"\n== {title} ==")
        if subtitle:
            print(subtitle)
        return
    text = Text()
    text.append(title + "\n", style=f"bold {theme['primary']}")
    if subtitle:
        text.append(subtitle, style="dim")
    console.print(Panel(Align.center(text), border_style=theme["primary"], box=box.DOUBLE, padding=(1, 3)))
    console.print()

def loading(message, theme_key="start", duration=0.6):
    theme = _theme(theme_key)
    if not RICH:
        print(f"{message}...")
        return
    with Progress(
        SpinnerColumn(style=theme["primary"]),
        TextColumn(f"[{theme['accent']}]" + "{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        progress.add_task(message, total=None)
        sleep(duration)

def stat_card(label, value, icon, theme_key, color=None):
    theme = _theme(theme_key)
    border = color or theme["accent"]
    text_color = color or theme["primary"]
    if not RICH:
        return f"[{icon} {label}: {value}]"
    body = Align.center(Text(f"{icon}\n\n{value}\n{label}", style=f"bold {text_color}", justify="center"))
    return Panel(body, border_style=border, box=box.ROUNDED, width=20, height=6)

def dashboard(theme_key, subtitle, art_text, stats):
    clear()
    banner(theme_key, art_text, subtitle)
    if not RICH:
        for s in stats:
            print(stat_card(*s[:3], theme_key))
        print()
        return
    cards = []
    for s in stats:
        if len(s) == 4:
            label, value, icon, color = s
        else:
            label, value, icon = s
            color = None
        cards.append(stat_card(label, value, icon, theme_key, color))
    console.print(Columns(cards, equal=True, expand=True))
    console.print()

def finance_dashboard(title, subtitle, asset, liability, theme_key="finance"):
    asset = float(asset or 0)
    liability = float(liability or 0)
    diff = asset - liability
    clear()
    banner(theme_key, None, subtitle)
    header(title, subtitle, theme_key)
    cards = [
        stat_card("Assets", format_currency(asset), "📈", theme_key, PROFIT_COLOR),
        stat_card("Liabilities", format_currency(liability), "📉", theme_key, LOSS_COLOR),
    ]
    if diff > 0:
        cards.append(stat_card("Net Profit", format_currency(diff), "💰", theme_key, PROFIT_COLOR))
    elif diff < 0:
        cards.append(stat_card("Net Loss", format_currency(abs(diff)), "💸", theme_key, LOSS_COLOR))
    else:
        cards.append(stat_card("Break-even", format_currency(0), "⚖ ", theme_key, NEUTRAL_COLOR))

    if not RICH:
        for c in cards:
            print(c)
        return
    console.print(Columns(cards, equal=True, expand=True))
    console.print()

def menu(theme_key, title, options, allow_exit=True, exit_label="Exit"):
    """options: dict {key: label}. Returns the chosen key (validated)."""
    theme = _theme(theme_key)
    all_options = dict(options)
    if allow_exit:
        all_options["0"] = exit_label

    if not RICH:
        print(f"\n-- {title} --")
        for k, v in all_options.items():
            print(f"  [{k}] {v}")
        choice = input("Choice: ")
        while choice not in all_options:
            print("Please pick a valid choice.")
            choice = input("Choice: ")
        return choice
    table = Table.grid(padding=(0, 2))
    table.add_column(justify="right", style=f"bold {theme['accent']}")
    table.add_column(style="white")
    for k, v in options.items():
        table.add_row(f"[{k}]", v)
    if allow_exit:
        table.add_row("[0]", f"[dim]{exit_label}[/dim]")
    console.print(Panel(table, title=f"[bold]{title}[/bold]", border_style=theme["primary"], box=box.ROUNDED))
    return Prompt.ask(
        f"[{theme['accent']}]Select an option[/{theme['accent']}]",
        choices=list(all_options.keys()),
        show_choices=False,
    )

def select(theme_key, title, options):
    return menu(theme_key, title, options, allow_exit=False)

def ask(prompt_text, theme_key="start"):
    theme = _theme(theme_key)
    if not RICH:
        return input(prompt_text + "\n")
    return Prompt.ask(f"[{theme['accent']}]{prompt_text}[/{theme['accent']}]")

def ask_valid(prompt_text, valid_list, theme_key="start", error_msg="Please enter a valid value.", allow=None):
    allow = allow or set()
    while True:
        val = ask(prompt_text, theme_key)
        if val in valid_list or val in allow:
            return val
        error(error_msg, theme_key)

def confirm(prompt_text, theme_key="start"):
    theme = _theme(theme_key)
    if not RICH:
        return input(f"{prompt_text} (yes/no): ").strip().lower() == "yes"
    ans = Prompt.ask(f"[{theme['accent']}]{prompt_text}[/{theme['accent']}]", choices=["yes", "no"], show_choices=True)
    return ans == "yes"

def pause(theme_key="start", message="Press Enter to continue"):
    theme = _theme(theme_key)
    if not RICH:
        input(f"\n{message}...")
        return
    console.input(f"\n[{theme['accent']}]{message}...[/{theme['accent']}]")

def error(msg, theme_key="start"):
    if not RICH:
        print(f"!! {msg}")
        return
    console.print(Panel(Text(msg, style="bold white"), title="✗ Error", title_align="center",
                         border_style="red", box=box.ROUNDED, padding=(1, 2)))

def success(msg):
    if not RICH:
        print(f">> {msg}")
        return
    console.print(Panel(Text(msg, style="bold white"), title="✔ Success", title_align="center",
                         border_style="green", box=box.ROUNDED, padding=(1, 2)))

def warning(msg, theme_key="start"):
    if not RICH:
        print(f"** {msg}")
        return
    console.print(Panel(Text(msg, style="bold white"), title="⚠ Warning", title_align="center",
                         border_style="yellow", box=box.ROUNDED, padding=(1, 2)))

def info(msg, theme_key="start"):
    theme = _theme(theme_key)
    if not RICH:
        print(msg)
        return
    console.print(f"[{theme['accent']}]{msg}[/{theme['accent']}]")

def _panel(body, title, theme_key, wide=False):
    theme = _theme(theme_key)
    if not RICH:
        return f"--- {title} ---\n{body}\n"
    return Panel(body, title=title, border_style=theme["accent"], box=box.ROUNDED, width=None if wide else 42)

def lawyer_card(row, theme_key="lawyer"):
    emp_id, first, last, doj, pos, salary, bonus, avail, won, lost = row
    available = str(avail).strip().lower() == "yes"
    status = "[green]● Available[/green]" if available else "[red]● Unavailable[/red]"
    if not RICH:
        status = "Available" if available else "Unavailable"
    body = (
        f"[bold]{first} {last}[/bold]\n"
        f"[dim]{pos}[/dim]\n\n"
        f"Salary        {format_currency(salary)}\n"
        f"Case Bonus    {format_currency(bonus)}\n"
        f"Joined        {format_date(doj)}\n"
        f"Status        {status}\n"
        f"Won           {won}\n"
        f"Lost          {lost}\n"
    )
    return _panel(body, f"⚖  {emp_id}", theme_key)

def case_card(row, theme_key="manager"):
    case_no, client, status, lead, l2, l3, l4 = row
    color = {"Open": "yellow", "Closed": "green", "Unassigned": "red"}.get(status, "white")
    status_disp = f"[{color}]{status}[/{color}]" if RICH else status
    team = ", ".join([x for x in [lead, l2, l3, l4] if x]) or ("[dim]None assigned[/dim]" if RICH else "None assigned")
    body = (
        f"[bold]{client}[/bold]\n"
        f"Status    {status_disp}\n\n"
        f"Lawyers   {team}"
    )
    return _panel(body, f"📁 {case_no}", theme_key)

def hearing_card(row, theme_key="manager"):
    verdict = row[4]
    color = {"Won": "green", "Lost": "red", "Pending": "yellow",
             "Further Hearings": "cyan", "Closed": "green"}.get(verdict, "white")
    verdict_disp = f"[{color}]{verdict}[/{color}]" if RICH else verdict
    body = (
        f"Hearing #{row[3]}\n"
        f"Date      {format_date(row[2])}\n"
        f"Venue     {row[5]}\n"
        f"Court     {row[6]}\n"
        f"Verdict   {verdict_disp}"
    )
    return _panel(body, f"🧑‍⚖  {row[1]}", theme_key)

def show_cards(panels, columns=True):
    if not panels:
        info("Nothing to show here.")
        return
    if not RICH:
        for p in panels:
            print(p)
        return
    if columns:
        console.print(Columns(panels, equal=True, expand=True))
    else:
        for p in panels:
            console.print(p)
    console.print()

def finance_card(title, asset, liability, theme_key="finance"):
    asset = float(asset or 0)
    liability = float(liability or 0)
    diff = asset - liability
    if diff > 0:
        result = f"[{PROFIT_COLOR}]Profit  {format_currency(diff)}[/{PROFIT_COLOR}]" if RICH else f"Profit  {format_currency(diff)}"
    elif diff < 0:
        result = f"[{LOSS_COLOR}]Loss  {format_currency(abs(diff))}[/{LOSS_COLOR}]" if RICH else f"Loss  {format_currency(abs(diff))}"
    else:
        result = f"[{NEUTRAL_COLOR}]Break-even[/{NEUTRAL_COLOR}]" if RICH else "Break-even"
    body = (
        f"Assets         [{PROFIT_COLOR}]{format_currency(asset)}[/{PROFIT_COLOR}]\n"
        f"Liabilities    [{LOSS_COLOR}]{format_currency(liability)}[/{LOSS_COLOR}]\n\n"
        f"{result}"
    )
    panel = _panel(body, f"💰 {title}", theme_key, wide=True)
    if RICH:
        console.print(panel)
        console.print()
    else:
        print(panel)

def table(title, columns, rows, theme_key="start"):
    theme = _theme(theme_key)
    if not RICH:
        print(f"\n-- {title} --")
        print(" | ".join(columns))
        for r in rows:
            print(" | ".join(str(c) for c in r))
        return
    t = Table(title=title, title_style=f"bold {theme['primary']}", header_style=f"bold {theme['accent']}",
              box=box.ROUNDED, show_header=True, padding=(0, 1), row_styles=["", "dim"])
    for col in columns:
        t.add_column(col)
    for r in rows:
        t.add_row(*[str(c) for c in r])
    console.print(t)
    console.print()

def lawyers_table(rows, theme_key="manager", title="All Lawyers"):
    columns = ["ID", "Name", "Position", "Salary", "Case Bonus", "Joined", "Available", "Won", "Lost"]
    display_rows = []
    for row in rows:
        emp_id, first, last, doj, pos, salary, bonus, avail, won, lost = row
        available = str(avail).strip().lower() == "yes"
        avail_disp = f"[{PROFIT_COLOR}]Yes[/{PROFIT_COLOR}]" if (RICH and available) else (
            "Yes" if available else (f"[{LOSS_COLOR}]No[/{LOSS_COLOR}]" if RICH else "No"))
        display_rows.append([emp_id, f"{first} {last}", pos, format_currency(salary),
                              format_currency(bonus), format_date(doj), avail_disp, won, lost])
    table(title, columns, display_rows, theme_key)

def cases_table(rows, theme_key="manager", title="Cases"):
    columns = ["Case No", "Client", "Status", "Lead", "2nd", "3rd", "4th"]
    display_rows = []
    color_map = {"Open": "yellow", "Closed": PROFIT_COLOR, "Unassigned": LOSS_COLOR}
    for row in rows:
        case_no, client, status, lead, l2, l3, l4 = row
        color = color_map.get(status, "white")
        status_disp = f"[{color}]{status}[/{color}]" if RICH else status
        display_rows.append([case_no, client, status_disp, lead or "-", l2 or "-", l3 or "-", l4 or "-"])
    table(title, columns, display_rows, theme_key)

def hearings_table(rows, theme_key="manager", title="Hearings"):
    columns = ["Case No", "Hearing #", "Date", "Verdict", "Venue", "Court"]
    color_map = {"Won": PROFIT_COLOR, "Lost": LOSS_COLOR, "Pending": "yellow",
                 "Further Hearings": "cyan", "Closed": PROFIT_COLOR}
    display_rows = []
    for row in rows:
        verdict = row[4]
        color = color_map.get(verdict, "white")
        verdict_disp = f"[{color}]{verdict}[/{color}]" if RICH else verdict
        display_rows.append([row[1], row[3], format_date(row[2]), verdict_disp, row[5], row[6]])
    table(title, columns, display_rows, theme_key)

def farewell(msg):
    success(msg)
