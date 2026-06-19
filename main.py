from telegram import send_message
from storage import save_lead_to_csv
from leads import is_valid_lead, get_lead_status, create_message
from data import leads


    
for lead in leads:

    if is_valid_lead(lead):

        status = get_lead_status(lead)

        message = create_message(lead, status)

        status_code = send_message(message)

        print(status_code)

        save_lead_to_csv(lead, status)

    else:
        print("❌ Невалидная заявка")
