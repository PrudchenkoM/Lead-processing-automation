import csv


def save_lead_to_csv(lead, status):

    with open(
        "leads.csv",
        "a",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.writer(file, delimiter=";")

        writer.writerow([
            lead["name"],
            lead["service"],
            lead["budget"],
            lead["source"],
            status
        ])