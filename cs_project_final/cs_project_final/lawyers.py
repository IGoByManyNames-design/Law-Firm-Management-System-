import mysql.connector
import art
import ui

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

current_lawyer = ''
THEME = 'lawyer'

def password():
    global current_lawyer
    true_pass = []
    ui.clear()
    ui.banner(THEME, art.lawyer_menu, 'Sign in to the Lawyer Portal')
    cursor = db_connection.cursor(buffered=True)
    cursor.execute('SELECT emp_id FROM lawyers')
    passwords = cursor.fetchall()
    for i in passwords:
        true_pass.append(i[0])
    current_lawyer = ui.ask_valid('Please provide your lawyer id:', true_pass, THEME,
                                   'Please enter a valid lawyer id.')
    cursor.close()
    return

def view_lawyer():
    global current_lawyer
    ui.clear()
    ui.header('Your Record', '', THEME)
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute('SELECT * FROM lawyers WHERE emp_id = %s', (current_lawyer,))
        lawyer = cursor.fetchone()
        ui.show_cards([ui.lawyer_card(lawyer, THEME)])
    except mysql.connector.Error as err:
        ui.error(f"Error fetching data: {err}", THEME)
    finally:
        cursor.close()

def view_lawyer_case():
    cursor = db_connection.cursor(buffered=True)
    ch = ui.select(THEME, 'Which cases would you like to see?', {
        '1': 'Open cases',
        '2': 'Closed cases',
    })
    if ch == '1':
        cursor.execute("SELECT * FROM cases WHERE (lead_lawyer_id = %s OR lawyer_2 = %s OR lawyer_3 = %s OR lawyer_4 = %s) AND status = %s",
                        (current_lawyer, current_lawyer, current_lawyer, current_lawyer, 'Open'))
    else:
        cursor.execute("SELECT * FROM cases WHERE (lead_lawyer_id = %s OR lawyer_2 = %s OR lawyer_3 = %s OR lawyer_4 = %s) AND status = %s",
                        (current_lawyer, current_lawyer, current_lawyer, current_lawyer, 'Closed'))
    case = cursor.fetchall()
    ui.clear()
    ui.header('Your Cases', '', THEME)
    ui.show_cards([ui.case_card(row, THEME) for row in case])
    cursor.close()

def _dashboard():
    cursor = db_connection.cursor(buffered=True)
    cursor.execute('SELECT * FROM lawyers WHERE emp_id = %s', (current_lawyer,))
    lawyer = cursor.fetchone()
    if not lawyer:
        cursor.close()
        return None
    
    cursor.execute("SELECT COUNT(*) FROM cases WHERE (lead_lawyer_id = %s OR lawyer_2 = %s OR lawyer_3 = %s OR lawyer_4 = %s) AND status = %s",
                    (current_lawyer, current_lawyer, current_lawyer, current_lawyer, 'Open'))
    open_cases = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM cases WHERE (lead_lawyer_id = %s OR lawyer_2 = %s OR lawyer_3 = %s OR lawyer_4 = %s) AND status = %s",
                    (current_lawyer, current_lawyer, current_lawyer, current_lawyer, 'Closed'))
    closed_cases = cursor.fetchone()[0]
    cursor.close()

    ui.dashboard(THEME, f"Welcome back, {lawyer[1]} {lawyer[2]}", art.lawyer_menu, [
        ("Position", lawyer[4], "⚖ "),
        ("Open Cases", open_cases, "📂"),
        ("Closed Cases", closed_cases, "✅"),
        ("Case Bonus", f"₹{float(lawyer[6] or 0):,.0f}", "💰"),
    ])
    return lawyer

def lawyers_menu():
    global current_lawyer
    m_l_choice = ''
    while m_l_choice != '0':
        cursor = db_connection.cursor(buffered=True)
        try:
            lawyer = _dashboard()
            if not lawyer:
                ui.error("Lawyer record not found.", THEME)
                break
            m_l_choice = ui.menu(THEME, 'Lawyer Portal', {
                '1': 'View your record',
                '2': 'View your current case details',
            }, exit_label='Exit the Lawyer Portal')
            if m_l_choice == '1':
                view_lawyer()
                ui.pause(THEME, 'Enter anything to return to the Lawyer Portal')
            elif m_l_choice == '2':
                view_lawyer_case()
                ui.pause(THEME, 'Enter anything to return to the Lawyer Portal')
            else:
                break
        except mysql.connector.Error as err:
            ui.error(f"Error executing statement: {err}", THEME)
            ui.pause(THEME)
        finally:
            cursor.close()
    return
