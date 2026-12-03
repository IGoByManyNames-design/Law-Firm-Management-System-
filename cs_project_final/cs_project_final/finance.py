import mysql.connector
import art
import ui
import manager
import datetime

try:
    db_connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="dps",
        database="project",
        charset='utf8'
    )
except mysql.connector.Error as err:
    print(f"Error connecting to database: {err}")
    exit()

current_case = ''
THEME = 'finance'

cursor = db_connection.cursor(buffered=True)
try:
    cursor.execute('UPDATE lawyers SET case_bonus = 0')
    db_connection.commit()
    lawyers_postion_per = {
        'Paralegal': 0.05,
        'Associate': 0.075,
        'Junior Partner': 0.1,
        'Senior Partner': 0.125,
        'Name Partner': 0.15
    }
    today = datetime.date.today()
    if today.month >= 4:
        fy_start = f"{today.year}-04-01"
        fy_end = f"{today.year + 1}-03-31"
    else:
        fy_start = f"{today.year - 1}-04-01"
        fy_end = f"{today.year}-03-31"
    sql = """
        SELECT cases.* FROM cases
        JOIN (
            SELECT case_no, MIN(hearing_date) AS start_date
            FROM hearings
            GROUP BY case_no
        ) AS first_hearings ON cases.case_no = first_hearings.case_no
        WHERE first_hearings.start_date BETWEEN %s AND %s
    """
    cursor.execute(sql, (fy_start, fy_end))
    cases = cursor.fetchall()
    case_details = {}
    for row in cases:
        count = 0
        if row[3] is not None:
            count += 1
            if row[4] is not None:
                count += 1
                if row[5] is not None:
                    count += 1
                    if row[6] is not None:
                        count += 1
        case_details[row[0]] = count
    cursor.execute('SELECT case_no, ANY_VALUE(level_of_court), MAX(hearing_number), ANY_VALUE(verdict) FROM hearings GROUP BY case_no')
    hearings = cursor.fetchall()
    for row in hearings:
        count = row[2]
        if row[1] == 'District Court':
            firm_per = 0.3
            earn_multiplier = 1
        elif row[1] == 'High Court':
            firm_per = 0.35
            earn_multiplier = 1.5
        if row[1] == 'Supreme Court':
            firm_per = 0.4
            earn_multiplier = 2
        list1 = [case_details[row[0]], count, firm_per, earn_multiplier, row[3]]
        case_details[row[0]] = list1

    case_signing = 100000
    case_expense = 0
    case_earning = 0
    case_finance = {}
    for row in cases:
        if type(case_details[row[0]]) is int:
            continue
        case_net_bonus = 0
        case_expense = case_details[row[0]][1] * (case_details[row[0]][0] * 15000)
        if case_details[row[0]][4] == 'Won':
            case_earning = ((case_details[row[0]][2] * case_details[row[0]][3]) * (case_details[row[0]][1] * (case_details[row[0]][0] * 50000))) + case_signing
        else:
            case_earning = case_signing
        case_finance[row[0]] = [case_earning, case_expense]

        for i in range(case_details[row[0]][0]):
            cursor.execute('SELECT emp_id, position FROM lawyers WHERE emp_id = %s', (row[i + 3],))
            lawyers = cursor.fetchone()
            if case_earning >= case_expense:
                case_bonus = lawyers_postion_per[lawyers[1]] * (case_earning - case_expense)
            else:
                case_bonus = 0
            case_net_bonus += case_bonus
            cursor.execute('UPDATE lawyers SET case_bonus = case_bonus + %s WHERE emp_id = %s', (case_bonus, row[i + 3]))
        case_finance[row[0]] = [case_earning, (case_net_bonus + case_expense)]
    db_connection.commit()

except mysql.connector.Error as err:
    print(f"Error fetching data: {err}")

finally:
    cursor.close()

def _totals():
    cursor = db_connection.cursor(buffered=True)
    cursor.execute('SELECT sum(salary) FROM lawyers')
    lawyer_finance = cursor.fetchone()
    cursor.close()
    asset = 0
    liabilities = float(lawyer_finance[0] or 0)
    for i in case_finance.values():
        asset += i[0]
        liabilities += i[1]
    return asset, liabilities

def finance():
    asset, liabilities = _totals()
    ui.finance_dashboard('Firm Financial Overview', 'Current Financial Year', asset, liabilities, THEME)
    ui.pause(THEME, 'Enter anything to return to the Finance Portal')

def finance_case():
    manager.password_case()
    asset = case_finance[manager.current_case][0]
    liabilities = case_finance[manager.current_case][1]
    ui.finance_dashboard(f'Case Financial Overview — {manager.current_case}',
                          'Current Financial Year', asset, liabilities, THEME)
    ui.pause(THEME, 'Enter anything to return to the Finance Portal')

def _dashboard():
    asset, liabilities = _totals()
    diff = asset - liabilities
    if diff > 0:
        verdict, color = "Net Profit", ui.PROFIT_COLOR
    elif diff < 0:
        verdict, color = "Net Loss", ui.LOSS_COLOR
    else:
        verdict, color = "Break-even", ui.NEUTRAL_COLOR
    ui.dashboard(THEME, 'Financial year snapshot', art.finance, [
        ("Assets", ui.format_currency(asset), "📈", ui.PROFIT_COLOR),
        ("Liabilities", ui.format_currency(liabilities), "📉", ui.LOSS_COLOR),
        (verdict, ui.format_currency(abs(diff)), "💰", color),
        ("Cases Tracked", len(case_finance), "📁"),
    ])

def finance_menu():
    ch = ''
    while ch != '0':
        _dashboard()
        ch = ui.menu(THEME, 'Finance Portal', {
            '1': 'View Finance of the Firm',
            '2': 'View Finance of a Case',
        }, exit_label='Exit the Finance Portal')
        if ch == '1':
            finance()
        elif ch == '2':
            finance_case()
        elif ch == '0':
            pass
