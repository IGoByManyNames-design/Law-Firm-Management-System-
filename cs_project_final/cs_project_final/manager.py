import mysql.connector
import art
import ui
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

current_lawyer = ''
current_case = ''
THEME = 'manager'

def _next_id(last_id, alpha_len):
    alpha = last_id[:alpha_len]
    num_len = len(last_id) - alpha_len
    num = int(last_id[alpha_len:]) + 1
    return alpha + str(num).zfill(num_len)

def add_lawyer():
    ui.clear()
    ui.header('Add a Lawyer', "Enter the new lawyer's information", THEME)
    cursor = db_connection.cursor(buffered=True)

    # emp_id
    cursor.execute("SELECT MAX(emp_id) FROM lawyers")
    last_id = cursor.fetchone()[0]
    id = _next_id(last_id, 3)

    # first_name / last_name
    f_name = ui.ask('What is the first name of the lawyer?(Press 0 to exit)', THEME)
    if f_name == '0':
        cursor.close()
        return
    l_name = ui.ask('What is the last name of the lawyer?', THEME)

    # date of joining
    doj = datetime.date.today()

    # position
    pos_choice = ui.select(THEME, 'What is the position of the lawyer?', {
        '1': 'Paralegal',
        '2': 'Associate',
        '3': 'Junior Partner',
        '4': 'Senior Partner',
        '5': 'Name Partner',
    })
    pos_map = {'1': 'Paralegal', '2': 'Associate', '3': 'Junior Partner', '4': 'Senior Partner', '5': 'Name Partner'}
    pos = pos_map[pos_choice]

    # salary
    salary_map = {
        'Paralegal': 500000, 'Associate': 750000, 'Junior Partner': 1000000,
        'Senior Partner': 2500000, 'Name Partner': 4000000,
    }
    salary = salary_map[pos]
    ui.loading('Adding lawyer to the database', THEME)
    try:
        sql = """INSERT INTO lawyers (emp_id, first_name, last_name, date_of_joining,
                position, salary, case_bonus, is_available)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        val = (id, f_name, l_name, doj, pos, salary, 0, 'yes')
        cursor.execute(sql, val)
        db_connection.commit()
        ui.success(f"Lawyer {f_name} {l_name} added successfully!\nEmployee ID: {id}")
    except mysql.connector.Error as err:
        ui.error(f"Error: {err}", THEME)
    finally:
        cursor.close()

def view_all_lawyer():
    ui.clear()
    ui.header('All Lawyers', 'Select a sorting preference', THEME)
    view_choice = ui.select(THEME, 'How do you want the table sorted?', {
        '1': 'Sort by ID Number',
        '2': 'Sort by Position',
    })
    cursor = db_connection.cursor(buffered=True)
    try:
        if view_choice == '1':
            cursor.execute('SELECT * FROM lawyers')
        else:
            cursor.execute('SELECT * FROM lawyers ORDER BY salary DESC')
        records = cursor.fetchall()
        ui.clear()
        ui.header('All Lawyers', f"{len(records)} lawyer(s) on record", THEME)
        ui.lawyers_table(records, THEME)
        ui.pause(THEME, 'Enter anything to return to the Manager Portal')
    except mysql.connector.Error as err:
        ui.error(f"Error fetching data: {err}", THEME)
    finally:
        cursor.close()

def password():
    global current_lawyer
    true_pass = []
    ui.clear()
    ui.header('Select a Lawyer', 'Manager sign-in', THEME)
    cursor = db_connection.cursor(buffered=True)
    cursor.execute('SELECT emp_id FROM lawyers')
    passwords = cursor.fetchall()
    for i in passwords:
        true_pass.append(i[0])
    current_lawyer = ui.ask_valid('Please provide the lawyer id:', true_pass, THEME,
                                   'Please enter a valid lawyer id.')
    cursor.close()
    return

def password_case():
    global current_case
    true_pass = []
    ui.clear()
    ui.header('Select a Case', 'Manager sign-in', THEME)
    cursor = db_connection.cursor(buffered=True)
    cursor.execute('SELECT case_no FROM cases')
    passwords = cursor.fetchall()
    for i in passwords:
        true_pass.append(i[0])
    current_case = ui.ask_valid('Please provide the case no:', true_pass, THEME,
                                 'Please enter a valid case no.')
    cursor.close()
    return

def promote():
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute('SELECT * FROM lawyers WHERE emp_id = %s', (current_lawyer,))
        lawyer = cursor.fetchone()
        position = ['Paralegal', 'Associate', 'Junior Partner', 'Senior Partner', 'Name Partner']
        options = {}
        position_num = 0
        for i in position:
            if i == lawyer[4]:
                continue
            position_num += 1
            options[str(position_num)] = i
        
        options[str(position_num + 1)] = 'Exit'
        pos_choice = ui.select(THEME, f"New position for {lawyer[1]} {lawyer[2]} (currently {lawyer[4]})", options)
        new_pos = options[pos_choice]
        if new_pos == 'Exit':
            cursor.close()
            return
        salary_map = {
            'Paralegal': 500000, 'Associate': 750000, 'Junior Partner': 1000000,
            'Senior Partner': 2500000, 'Name Partner': 4000000,
        }
        new_salary = salary_map[new_pos]
        ui.loading('Updating lawyer record', THEME)
        cursor.execute("UPDATE lawyers SET position = %s, salary = %s WHERE emp_id = %s",
                        (new_pos, new_salary, current_lawyer))
        db_connection.commit()
        ui.success(f"{lawyer[1]} {lawyer[2]} updated to {new_pos}.")
        ui.pause(THEME)
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
    finally:
        cursor.close()

def delete():
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute('SELECT * FROM lawyers WHERE emp_id = %s', (current_lawyer,))
        lawyer = cursor.fetchone()
        ui.warning(f"You are about to fire {lawyer[1]} {lawyer[2]}. This cannot be undone.", THEME)
        if ui.confirm('Are you sure you want to proceed?', THEME):
            ui.loading('Removing lawyer from the database', THEME)
            cursor.execute("UPDATE cases SET lead_lawyer_id = NULL WHERE lead_lawyer_id = %s", (current_lawyer,))
            cursor.execute("UPDATE cases SET lawyer_2 = NULL WHERE lawyer_2 = %s", (current_lawyer,))
            cursor.execute("UPDATE cases SET lawyer_3 = NULL WHERE lawyer_3 = %s", (current_lawyer,))
            cursor.execute("UPDATE cases SET lawyer_4 = NULL WHERE lawyer_4 = %s", (current_lawyer,))
            
            empty_cases_sql = """
                UPDATE cases 
                SET status = 'Unassigned' 
                WHERE lead_lawyer_id IS NULL 
                  AND lawyer_2 IS NULL 
                  AND lawyer_3 IS NULL 
                  AND lawyer_4 IS NULL 
                  AND status != 'Closed'
            """
            cursor.execute(empty_cases_sql)
            cursor.execute('DELETE FROM lawyers WHERE emp_id = %s', (current_lawyer,))
            db_connection.commit()            
            ui.success(f"Successfully fired {lawyer[1]} {lawyer[2]}.")
            ui.pause(THEME, 'Press anything to return to the Manager Portal')
        else:
            ui.info('Process stopped.', THEME)
            ui.pause(THEME, 'Press anything to return to the manager lawyer menu')
            
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
        
    finally:
        cursor.close()

def view_cases():
    ui.clear()
    ui.header('Cases', 'Select which cases to view', THEME)
    view_choice = ui.select(THEME, 'What cases do you want to view?', {
        '1': 'Currently Assigned (Open) Cases',
        '2': 'Unassigned Cases',
        '3': 'Closed Cases',
    })
    cursor = db_connection.cursor(buffered=True)
    try:
        status_map = {'1': 'Open', '2': 'Unassigned', '3': 'Closed'}
        cursor.execute("SELECT * FROM cases WHERE status=%s", (status_map[view_choice],))
        records = cursor.fetchall()
        ui.clear()
        ui.header('Cases', f"{len(records)} {status_map[view_choice].lower()} case(s)", THEME)
        ui.cases_table(records, THEME)
        ui.pause(THEME, 'Press anything to return to the Manager Portal')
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
    ui.header("Lawyer's Cases", '', THEME)
    ui.cases_table(case, THEME)
    ui.pause(THEME)
    cursor.close()

def assign_case():
    ui.clear()
    ui.header('Assign a Case', '', THEME)
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute('SELECT * FROM lawyers WHERE emp_id = %s', (current_lawyer,))
        lawyer = cursor.fetchone()
        if lawyer[7] == 'no':
            ui.error('This action could not be completed.\nThe lawyer already has a case assigned.', THEME)
            ui.pause(THEME, 'Press anything to return to the Manage Lawyer menu')
        else:
            salary = lawyer[5]
            cursor.execute('SELECT * FROM cases LEFT JOIN lawyers on cases.lead_lawyer_id = lawyers.emp_id where (((cases.lawyer_2 is null or cases.lawyer_3 is null or cases.lawyer_4 is null) and lawyers.salary >= %s) or cases.status = %s)',
                            (salary, 'Unassigned'))
            case = cursor.fetchall()
            if not case:
                ui.error("There are currently no unassigned cases available.", THEME)
                ui.pause(THEME)
                return
            ui.show_cards([ui.case_card(row[:7], THEME) for row in case])
            valid_cases = [row[0] for row in case]
            ch = ui.ask_valid('Enter the Case No. of the case to be assigned (0 to exit):', valid_cases, THEME,
                               'Please pick a valid Case No.', allow={'0'})
            if ch == '0':
                ui.info('Exiting...', THEME)
                return

            check = 0
            cursor.execute('SELECT * FROM cases WHERE case_no = %s', (ch,))
            case_true = cursor.fetchone()
            if case_true[3] is not None:
                check += 1
                if case_true[4] is not None:
                    check += 1
                    if case_true[5] is not None:
                        check += 1
            ui.loading('Assigning case', THEME)
            if check == 0:
                cursor.execute('UPDATE cases SET lead_lawyer_id = %s, status = %s WHERE case_no = %s', (current_lawyer, 'Open', ch))
            elif check == 1:
                cursor.execute('UPDATE cases SET lawyer_2 = %s WHERE case_no = %s', (current_lawyer, ch))
            elif check == 2:
                cursor.execute('UPDATE cases SET lawyer_3 = %s WHERE case_no = %s', (current_lawyer, ch))
            elif check == 3:
                cursor.execute('UPDATE cases SET lawyer_4 = %s WHERE case_no = %s', (current_lawyer, ch))
            db_connection.commit()

            cursor.execute('SELECT * FROM cases WHERE (lead_lawyer_id = %s OR lawyer_2 = %s OR lawyer_3 = %s OR lawyer_4 = %s)',
                            (current_lawyer, current_lawyer, current_lawyer, current_lawyer))
            lawyer_update = cursor.fetchall()
            if len(lawyer_update) == 4:
                cursor.execute('UPDATE lawyers SET is_available = %s WHERE emp_id = %s', ('No', current_lawyer))
                db_connection.commit()
            ui.success(f"{lawyer[1]} {lawyer[2]} has been added to the case.")
            ui.pause(THEME)
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
    finally:
        cursor.close()

def assign_lawyer():
    ui.clear()
    ui.header('Assign a Lawyer', '', THEME)
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute('SELECT * FROM cases WHERE case_no = %s', (current_case,))
        case = cursor.fetchone()
        if case[3] is not None and case[4] is not None and case[5] is not None and case[6] is not None:
            ui.error('This action could not be completed.\nThe case already has the maximum number of lawyers assigned to it.', THEME)
            ui.pause(THEME, 'Press anything to return to the Manage Case menu')
        else:
            if case[3] is None:
                cursor.execute("SELECT * FROM lawyers WHERE is_available = %s", ('Yes',))
            else:
                sql = """
                    SELECT candidate.* FROM lawyers candidate
                    JOIN lawyers lead_lawyer ON lead_lawyer.emp_id = %s
                    WHERE candidate.is_available = 'Yes'
                      AND candidate.salary <= lead_lawyer.salary
                """
                cursor.execute(sql, (case[3],))
            lawyer = cursor.fetchall()
            if not lawyer:
                ui.error("There are currently no available lawyers.", THEME)
                ui.pause(THEME)
                return
            ui.show_cards([ui.lawyer_card(row, THEME) for row in lawyer])
            valid_lawyer = [row[0] for row in lawyer]
            ch = ui.ask_valid('Enter the Lawyer ID of the lawyer to be assigned (0 to exit):', valid_lawyer, THEME,
                               'Please pick a valid Lawyer ID.', allow={'0'})
            if ch == '0':
                ui.info('Exiting...', THEME)
                return
            chosen = next(row for row in lawyer if row[0] == ch)
            check = 0
            if case[3] is not None:
                check += 1
                if case[4] is not None:
                    check += 1
                    if case[5] is not None:
                        check += 1
            ui.loading('Assigning lawyer', THEME)
            if check == 0:
                cursor.execute('UPDATE cases SET lead_lawyer_id = %s, status = %s WHERE case_no = %s', (ch, 'Open', current_case))
            elif check == 1:
                cursor.execute('UPDATE cases SET lawyer_2 = %s WHERE case_no = %s', (ch, current_case))
            elif check == 2:
                cursor.execute('UPDATE cases SET lawyer_3 = %s WHERE case_no = %s', (ch, current_case))
            elif check == 3:
                cursor.execute('UPDATE cases SET lawyer_4 = %s WHERE case_no = %s', (ch, current_case))
            db_connection.commit()
            cursor.execute('SELECT * FROM cases WHERE (lead_lawyer_id = %s OR lawyer_2 = %s OR lawyer_3 = %s OR lawyer_4 = %s)',
                            (ch, ch, ch, ch))
            lawyer_update = cursor.fetchall()
            if len(lawyer_update) == 4:
                cursor.execute('UPDATE lawyers SET is_available = %s WHERE emp_id = %s', ('No', ch))
                db_connection.commit()
            ui.success(f"{chosen[1]} {chosen[2]} has been added to the case.")
            ui.pause(THEME)
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
    finally:
        cursor.close()

def add_case():
    ui.clear()
    ui.header('Add a Case', '', THEME)
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute("SELECT MAX(case_no) FROM cases")
        last_id = cursor.fetchone()[0]
        id = _next_id(last_id, 2)
        client = ui.ask('What is the Name of the Client?(Press 0 to exit)', THEME)
        if client == '0':
            cursor.close()
            return
        doj = datetime.date.today()

        level_ch = ui.select(THEME, 'Which level of court is the case taking place in?', {
            '1': 'District Court', '2': 'High Court', '3': 'Supreme Court', '0': 'Exit'
        })
        if level_ch == '0':
            cursor.close()
            return
        if level_ch == '1':
            level = 'District Court'
            venue_ch = ui.select(THEME, 'Location of the court', {
                '1': 'Pune', '2': 'Ahmedabad', '3': 'Jaipur', '4': 'Lucknow', '5': 'Chandigarh',
            })
            venue = {'1': 'Pune', '2': 'Ahmedabad', '3': 'Jaipur', '4': 'Lucknow', '5': 'Chandigarh'}[venue_ch]
        elif level_ch == '2':
            level = 'High Court'
            venue_ch = ui.select(THEME, 'Location of the court', {
                '1': 'Mumbai', '2': 'Chennai', '3': 'Kolkata', '4': 'Bengaluru', '5': 'Hyderabad',
            })
            venue = {'1': 'Mumbai', '2': 'Chennai', '3': 'Kolkata', '4': 'Bengaluru', '5': 'Hyderabad'}[venue_ch]
        else:
            level = 'Supreme Court'
            venue = 'New Delhi'
        ui.loading('Filing new case', THEME)
        sql = 'INSERT INTO cases (case_no, client_name, status, lead_lawyer_id) VALUES (%s, %s, %s, %s)'
        val = (id, client, 'Unassigned', None)
        cursor.execute(sql, val)
        db_connection.commit()
        sql = 'INSERT INTo hearings (case_no, hearing_date, hearing_number, verdict, venue, level_of_court, is_done) VALUES (%s, %s, %s, %s, %s, %s, %s)'
        val = (id, doj, 1, 'Pending', venue, level, 'No')
        cursor.execute(sql, val)
        db_connection.commit()
        ui.success(f"The new case has successfully been added.\nThe case no. is: {id}")
        ui.pause(THEME, 'Press anything to return to the Manager Portal')
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
    finally:
        cursor.close()

def view_hearings():
    cursor = db_connection.cursor(buffered=True)
    try:
        cursor.execute("SELECT * FROM hearings WHERE case_no = %s", (current_case,))
        hearing = cursor.fetchall()
        ui.clear()
        ui.header('Case Hearings', f"Case {current_case}", THEME)
        ui.hearings_table(hearing, THEME)
        ui.pause(THEME, 'Press anything to return to the Manager Portal')
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
    finally:
        cursor.close()

def add_hearing():
    ui.clear()
    ui.header("Add Hearing", "Update hearing outcome", THEME)
    cursor = db_connection.cursor(buffered=True)
    try:
        outcome_ch = ui.select(THEME, "What was the outcome of the hearing?", {
            '1': 'Adjourned',
            '2': 'Closed',
            '0': 'Exit'
        })
        if outcome_ch == '0':
            return            
        elif outcome_ch == '1':
            cursor.execute("UPDATE hearings SET verdict = %s, is_done = %s WHERE case_no = %s AND is_done = 'No'", ('Further Hearings', 'Yes', current_case))
            db_connection.commit()
            
            doj = datetime.date.today()
            cursor.execute('SELECT * FROM hearings WHERE case_no = %s ORDER BY hearing_number DESC', (current_case,))
            hearing = cursor.fetchone()
            hear_num = hearing[3] + 1
            venue = hearing[5]
            level = hearing[6]
            
            sql = 'INSERT INTO hearings (case_no, hearing_date, hearing_number, verdict, venue, level_of_court, is_done) VALUES (%s, %s, %s, %s, %s, %s, %s)'
            val = (current_case, doj, hear_num, 'Pending', venue, level, 'No')
            cursor.execute(sql, val)
            db_connection.commit()
            
            ui.success("The hearing has been updated to Adjourned.")
            ui.info("New hearing scheduled.", THEME)
            
        elif outcome_ch == '2':
            ruling_ch = ui.select(THEME, "What was the Ruling of the case?", {
                '1': 'Won',
                '2': 'Lost'
            })
            if ruling_ch == '1':
                verdict = 'Won'
                stat_column = 'won'
            else:
                verdict = 'Lost'
                stat_column = 'lost'
            ui.loading(f"Processing {verdict} case...", THEME)
            
            cursor.execute("UPDATE hearings SET verdict = %s, is_done = %s WHERE case_no = %s AND is_done = 'No'", (verdict, 'Yes', current_case))
            cursor.execute("UPDATE cases SET status = 'Closed' WHERE case_no = %s", (current_case,))
            cursor.execute("SELECT lead_lawyer_id, lawyer_2, lawyer_3, lawyer_4 FROM cases WHERE case_no = %s", (current_case,))
            case_lawyers = cursor.fetchone()
            
            for lawyer_id in case_lawyers:
                if lawyer_id is not None:
                    update_sql = f"UPDATE lawyers SET {stat_column} = IFNULL({stat_column}, 0) + 1 WHERE emp_id = %s"
                    cursor.execute(update_sql, (lawyer_id,))
                    
            db_connection.commit()
            ui.success(f"Case {current_case} closed as {verdict}! Lawyer statistics updated.")
            
        ui.pause(THEME)
        
    except mysql.connector.Error as err:
        ui.error(f"Error executing statement: {err}", THEME)
        ui.pause(THEME)
        
    finally:
        cursor.close()

def manage_lawyer():
    global current_lawyer
    m_l_choice = ''

    while m_l_choice != '0':
        cursor = db_connection.cursor(buffered=True)
        try:
            cursor.execute('SELECT * FROM lawyers WHERE emp_id = %s', (current_lawyer,))
            lawyer = cursor.fetchone()
            if not lawyer:
                ui.error("Lawyer record not found.", THEME)
                break
            ui.clear()
            ui.banner(THEME, art.manager_menu, 'Manage Lawyer')
            ui.show_cards([ui.lawyer_card(lawyer, THEME)])
            m_l_choice = ui.menu(THEME, f'Managing {lawyer[1]} {lawyer[2]}', {
                '1': 'View current case records',
                '2': 'Promote / Demote the lawyer',
                '3': 'Assign a case to the lawyer',
                '4': 'Fire the lawyer',
            }, exit_label='Back to the Manager Portal')
            if m_l_choice == '1':
                view_lawyer_case()
            elif m_l_choice == '2':
                promote()
            elif m_l_choice == '3':
                assign_case()
            elif m_l_choice == '4':
                delete()
            elif m_l_choice == '0':
                break
        except mysql.connector.Error as err:
            ui.error(f"Error executing statement: {err}", THEME)
            ui.pause(THEME)
        finally:
            cursor.close()
    return

def manage_case():
    global current_case
    m_l_choice = ''
    while m_l_choice != '0':
        cursor = db_connection.cursor(buffered=True)
        try:
            cursor.execute('SELECT * FROM cases WHERE case_no = %s', (current_case,))
            case = cursor.fetchone()
            if not case:
                ui.error("Case record not found.", THEME)
                break
            ui.clear()
            ui.banner(THEME, art.manager_menu, 'Manage Case')
            ui.show_cards([ui.case_card(case, THEME)])
            m_l_choice = ui.menu(THEME, f'Managing Case {case[0]}', {
                '1': 'View all Hearings',
                '2': 'Add a Hearing',
                '3': 'Assign the case to a lawyer',
            }, exit_label='Back to the Manager Portal')
            if m_l_choice == '1':
                view_hearings()
            elif m_l_choice == '2':
                add_hearing()
            elif m_l_choice == '3':
                assign_lawyer()
            elif m_l_choice == '0':
                break
        except mysql.connector.Error as err:
            ui.error(f"Error executing statement: {err}", THEME)
            ui.pause(THEME)
        finally:
            cursor.close()
    return

def _dashboard():
    cursor = db_connection.cursor(buffered=True)
    cursor.execute("SELECT COUNT(*) FROM lawyers")
    total_lawyers = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM cases WHERE status='Open'")
    open_cases = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM cases WHERE status='Unassigned'")
    unassigned = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM cases WHERE status='Closed'")
    closed = cursor.fetchone()[0]
    cursor.close()

    ui.dashboard(THEME, 'Firm overview at a glance', art.manager_menu, [
        ("Total Lawyers", total_lawyers, "👥"),
        ("Open Cases", open_cases, "📂", "yellow"),
        ("Unassigned", unassigned, "❓", ui.LOSS_COLOR),
        ("Closed Cases", closed, "✅", ui.PROFIT_COLOR),
    ])

def manager_menu():
    m_choice = ''
    while m_choice != '0':
        _dashboard()
        m_choice = ui.menu(THEME, 'Manager Portal', {
            '1': 'Add a lawyer',
            '2': 'View all lawyers',
            '3': 'Manage a lawyer',
            '4': 'View all cases',
            '5': 'Add a case',
            '6': 'Manage a case',
        }, exit_label='Exit the Manager Portal')
        if m_choice == '1':
            add_lawyer()
            ui.pause(THEME)
        elif m_choice == '2':
            view_all_lawyer()
        elif m_choice == '3':
            password()
            manage_lawyer()
        elif m_choice == '4':
            view_cases()
        elif m_choice == '5':
            add_case()
        elif m_choice == '6':
            password_case()
            manage_case()
        else:
            pass
    return
