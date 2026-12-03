import art
import ui
import manager
import lawyers
import finance

def start():
    start_menu_choice = ''
    while start_menu_choice != '0':
        ui.clear()
        ui.banner('start', art.start_menu, 'Welcome to the Garcia-Thomas-Lee Law Firm')

        start_menu_choice = ui.menu('start', 'Main Menu', {
            '1': 'Lawyer Portal',
            '2': 'Manager Portal',
            '3': 'Finance Portal',
        }, exit_label='Exit the application')

        if start_menu_choice == '1':
            ui.loading('Loading Lawyer Portal', 'lawyer')
            lawyers.password()
            lawyers.lawyers_menu()
        elif start_menu_choice == '2':
            ui.loading('Loading Manager Portal', 'manager')
            manager.manager_menu()
        elif start_menu_choice == '3':
            ui.loading('Loading Finance Portal', 'finance')
            finance.finance_menu()
        else:
            ui.farewell('Thank you for using the Garcia-Thomas-Lee Law Firm system!')
            ui.loading('Closing connections', 'start', duration=0.4)
            if manager.db_connection.is_connected():
                manager.db_connection.close()
            if lawyers.db_connection.is_connected():
                lawyers.db_connection.close()
            if finance.db_connection.is_connected():
                finance.db_connection.close()
    return

start()
