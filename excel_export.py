from openpyxl import Workbook


def export_to_excel(data):
    wb = Workbook()
    ws = wb.active

    ws.title = "Student Results"

    # Heading
    ws.append(["Roll No", "Student Name", "Marks"])

    # Data
    for roll, details in data.items():
        ws.append([
            roll,
            details["name"],
            details["marks"]
        ])

    wb.save("results.xlsx")

    print("Results exported successfully!")
    print("File Name: results.xlsx")